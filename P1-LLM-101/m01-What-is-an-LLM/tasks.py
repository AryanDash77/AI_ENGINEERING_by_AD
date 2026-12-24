news = "Company X reported a 20% fall in quarterly profit due to higher costs."

tasks = {
    "Summarise": "Summarise in 5 words",
    "Classify": "Label the sentiment as Positive, Negative or Neutral",
    "Translate": "Translate into Hindi",
    "Extract": "Extract the cause of the event"
}

for name, instruction in tasks.items():
    prompt = f"{instruction}:\n{news}"
    print(f"--- {name} ---\n{prompt}\n")

