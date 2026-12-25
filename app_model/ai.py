"""Optional AI helper. It is disabled until the user supplies an API key."""


def build_data_summary(df):
    """Create a compact, factual summary from the loaded country dataframe."""
    if df is None or df.empty:
        return "No country data is currently available."
    lines = [f"Rows: {len(df)}", f"Columns: {', '.join(map(str, df.columns))}"]
    for column in ["cases", "deaths", "recovered", "tests", "population"]:
        if column in df.columns:
            lines.append(f"Total {column}: {int(df[column].sum()):,}")
    if "continent" in df.columns and "cases" in df.columns:
        lines.append("Cases by continent: " + df.groupby("continent")["cases"].sum().sort_values(ascending=False).to_string())
    return "\n".join(lines)


def ask_ai(question, df, api_key, history=None, base_url=None, model="gpt-4o-mini"):
    """Ask an OpenAI-compatible model using a summary, not the full dataset."""
    if not api_key:
        return "AI is not configured. Add an API key to .streamlit/secrets.toml to enable this feature."
    try:
        from openai import OpenAI
        client_args = {"api_key": api_key}
        if base_url:
            client_args["base_url"] = base_url
        client = OpenAI(**client_args)
        messages = [{"role": "system", "content": "Answer only from the supplied data summary. If the summary does not contain the answer, say so. Be concise."}]
        messages.append({"role": "system", "content": build_data_summary(df)})
        for item in (history or [])[-6:]:
            if item.get("role") in {"user", "assistant"}:
                messages.append({"role": item["role"], "content": str(item.get("content", ""))})
        messages.append({"role": "user", "content": question})
        response = client.chat.completions.create(model=model, messages=messages, temperature=0.2)
        return response.choices[0].message.content or "The AI returned an empty response."
    except Exception as error:
        return f"The AI service could not answer the question: {error}"
