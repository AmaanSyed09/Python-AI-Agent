from dotenv import (
    load_dotenv,
)  # function to load environment variables from a .env file into os.environ
from pydantic import BaseModel  # pydantic's BaseModel for data validation
from langchain_openai import (
    ChatOpenAI,
    tools,
)  # LangChain wrapper for OpenAI-compatible LLMs

# from langchain_anthropic import ChatAnthropic  # LangChain wrapper for Anthropic models (imported for example)
from langchain_core.prompts import (
    ChatPromptTemplate,
)  # import for constructing chat prompts
from langchain_core.output_parsers import (
    PydanticOutputParser,
)  # import for parsing LLM outputs into structured data
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool  # import the custom search tool defined in tools.py
from tools import wikipedia_tool  # import the custom Wikipedia tool defined in tools.py
from tools import (
    save_tool,
)  # import the custom save to text file tool defined in tools.py
from tools import (
    save_to_txt,
)  # import the underlying function for saving to text, in case we want to use it directly as well

load_dotenv()  # load environment variables so API keys/config can be read from a .env file


class ResearchResponse(
    BaseModel
):  # define a Pydantic model for structured response , specify all fileds we want from our LLM Calls.
    topic: str
    summary: str
    sources: list[str]
    tool_used: list[str]


llm = ChatOpenAI(
    model="gpt-4o-mini"
    # model="gpt-4o"
)  # create an LLM client instance using the specified model
# llm2 = ChatAnthropic(model="claude-3-5-sonnet-20241022")  # example Anthropic client (commented out)
# response = llm.invoke("What is the capital of France?")  # invoke the LLM synchronously with a prompt
# print(response)  # output the model's response

parser = PydanticOutputParser(
    pydantic_object=ResearchResponse
)  # create an output parser that can take the LLM's response and parse it into a ResearchResponse object

# prompt template below.
# tem: construct a chat-style prompt from role/message templates
prompt = ChatPromptTemplate.from_messages(
    [
        # System role: global instructions for the assistant; include parser placeholder
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        # Placeholder for previously exchanged messages (chat history) inserted at runtime
        ("placeholder", "{chat_history}"),
        # Human role: where the user's current query is injected
        (
            "human",
            "{query}",
        ),  # you can also inject other variables like name, etc. to provide more context to the agent
        # Placeholder for the agent's internal scratchpad (chain-of-thought, tool outputs)
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)  # Partially render the prompt by filling in the format instructions the parser provides

tools = [
    search_tool,
    wikipedia_tool,
    save_tool,
]  # define a list of tools that the agent can use, in this case just the search tool defined in tools.py
agent = create_tool_calling_agent(
    llm=llm, prompt=prompt, tools=tools
)  # create an agent that can call tools, using the specified LLM and prompt template (no tools defined here for simplicity)

agent_executor = AgentExecutor(
    agent=agent, tools=tools, verbose=True
)  # create an executor to run the agent, with no tools and verbose output true for debugging
query = input(
    " what can i help you research ? : "
)  # get a query from the user dunamically to ask the agent
raw_response = agent_executor.invoke(
    {
        "query": query,
    }  # inject the user query into the agent's prompt when invoking it; you can also inject other variables if your prompt template includes them (like name, etc. for more context)
)  # invoke the agent with a query and a name (additional context for the agent)
# print(raw_response)  # print the raw response from the agent

# structured_response = parser.parse(raw_response.get("output")[0]["text"])  # parse the raw response using the Pydantic parser to get a structured ResearchResponse object

try:
    structured_response = parser.parse(
        raw_response["output"]
    )  # if the raw response is directly the text output, parse it directly; otherwise, if it's wrapped in an "output" field, extract and parse that. Adjust based on actual response structure.
    # print the structured response object, which should have the fields defined

except Exception as e:
    print(
        "error parsing response: ", e, "Raw response was: ", raw_response
    )  # catch and print any parsing errors along with the raw response for debugging
# print(structured_response.topic)  # access and print specific fields from the structured response
