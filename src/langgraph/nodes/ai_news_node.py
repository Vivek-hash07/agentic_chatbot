from pathlib import Path

from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate


class AiNewsNode:
    def __init__(self, llm):
        self.llm = llm
        self.tavily_client = TavilyClient()

    def fetch_news(self, state: dict) -> dict:
        frequency = state["timeframe"].strip().casefold()
        time_range_map = {"daily": "d", "weekly": "w", "monthly": "m"}
        if frequency not in time_range_map:
            raise ValueError(f"Unsupported news timeframe: {frequency}")

        response = self.tavily_client.search(
            query="Top Artificial Intelligence News in India and World",
            topic="news",
            time_range=time_range_map[frequency],
            include_answer="advanced",
            max_results=10,
        )
        return {"news_data": response.get("results", []), "timeframe": frequency}

    def summarize_news(self, state: dict) -> dict:
        news_items = state.get("news_data", [])
        prompt_template = ChatPromptTemplate.from_messages([
            (
                "system",
                "Summarize news articles in Markdown. For each item, include the "
                "date in YYYY-MM-DD format, a concise summary, and a source link. "
                "Sort from newest to oldest.",
            ),
            ("user", "Articles:\n{articles}"),
        ])

        articles_str = "\n\n".join(
            f"Content: {item.get('content', '')}\n"
            f"URL: {item.get('url', '')}\n"
            f"Date: {item.get('published_date', '')}"
            for item in news_items
        )

        response = self.llm.invoke(prompt_template.format(articles=articles_str))
        return {"summary": response.content}

    def save_results(self, state):
        frequency = state["timeframe"]
        summary = state["summary"]
        output_dir = Path("AINews")
        output_dir.mkdir(parents=True, exist_ok=True)
        filename = output_dir / f"{frequency}_summary.md"
        filename.write_text(
            f"# {frequency.capitalize()} AI News Summary\n\n{summary}",
            encoding="utf-8",
        )
        return {"filename": str(filename)}