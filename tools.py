from langchain_community.tools import (
    WikipediaQueryRun,
    DuckDuckGoSearchRun,
)  # example tools for web search and Wikipedia querying

from langchain_community.utilities import (
    WikipediaAPIWrapper,
)  # example utility for interacting with Wikipedia, could be used in a custom tool

from langchain_core.tools import Tool, tool  # base class for defining custom tools

from datetime import (
    datetime,
)  # standard library for working with dates and times, could be used in a tool for date-related queries


# creating our own custom tool
def save_to_txt(
    data: str, filename: str = "research_output.txt"
):  # function that takes in data and a filename, saves the data to a text file with a timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"


save_tool = Tool(
    name="save_text_to_file",  # name of the tool, used when calling it from the agent
    func=save_to_txt,
    description="Save structured researched data to a text file.",
)  # wrapping function as a tool that can be used by the agent to save outputs to a file

search = DuckDuckGoSearchRun()  # create an instance of the DuckDuckGo search tool

search_tool = Tool(
    name="DuckDuckGo_Search",  # need to have underscore in names
    func=search.run,
    # description="search the web for info.",
    description="Save the complete final research output to a text file. The input should be the full research report, not just a short topic or phrase.",
)

# Api wrapper for Wikipedia
api_wrapper = WikipediaAPIWrapper(
    top_k_results=5,
    # doc_content_char_max_length=100,
    doc_content_chars_max=100,
)  # create an instance of the Wikipedia API wrapper, configured parameter to return top 5 results, doc content max length of 100 characters

# Convert wrapper to a tool that can be used by the agent
wikipedia_tool = WikipediaQueryRun(
    api_wrapper=api_wrapper
)  # create a Wikipedia query tool using the API wrapper
