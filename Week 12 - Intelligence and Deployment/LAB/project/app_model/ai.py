"""
ai.py - Week 12: ask an AI model questions about the application's dataset.

Groq and OpenAI use the OpenAI-compatible Python client. The API key is supplied
at runtime and is never written into this file.
"""

from openai import OpenAI, OpenAIError

AI_PROVIDER = "groq"  # Change to "openai" if using an OpenAI API key.
AI_SETTINGS = {
    "groq": {"base_url": "https://api.groq.com/openai/v1", "model": "llama-3.3-70b-versatile"},
    "openai": {"base_url": None, "model": "gpt-4o-mini"},
}

SYSTEM_PROMPT = (
    "You are a careful data assistant inside a small app. You are given a summary "
    "of the app's dataset. Answer using only that summary. If the summary does not "
    "contain the answer, say so instead of guessing. Keep answers short."
)


def build_data_summary(df, sample_rows=5):
    """Summarise row count, columns, numeric statistics, categories and sample rows."""
    lines = [f"The dataset has {len(df)} rows and these columns: {', '.join(map(str, df.columns))}."]
    numbers = df.select_dtypes(include="number").drop(columns=["row_id"], errors="ignore")
    if not numbers.empty:
        lines.append("Numeric columns (count, mean, min, max):")
        lines.append(numbers.describe().loc[["count", "mean", "min", "max"]].round(2).to_string())
    for column in df.select_dtypes(exclude="number").columns:
        unique_count = df[column].nunique(dropna=True)
        if 1 < unique_count <= 20:
            counts = df[column].value_counts().head(10)
            lines.append(f"Rows per {column}: " + ", ".join(f"{key}: {value}" for key, value in counts.items()))
    lines.append(f"First {sample_rows} rows:")
    lines.append(df.head(sample_rows).to_string(index=False))
    return "\n".join(lines)


def make_client(api_key):
    """Create a client for the configured provider."""
    settings = AI_SETTINGS[AI_PROVIDER]
    return OpenAI(api_key=api_key, base_url=settings["base_url"])


def ask_ai(question, df, api_key=None, history=None, client=None):
    """Send the dataset summary, earlier messages and current question to the AI."""
    if client is None:
        if not api_key:
            return "No API key found. See the Ask AI page for how to add one."
        client = make_client(api_key)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": build_data_summary(df)},
    ]
    messages.extend(history or [])
    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            model=AI_SETTINGS[AI_PROVIDER]["model"],
            messages=messages,
            temperature=0.2,
        )
    except OpenAIError as error:
        return f"The AI service returned an error: {error}"
    return response.choices[0].message.content
