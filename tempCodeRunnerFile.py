import cohere

# Your API key here
co = cohere.Client('0i43qyhgq9Teb20ONPzBOxLE7sCoCfqCz5Sdk2CZ')

# Send a prompt
response = co.generate(
    model='command',
    prompt='Tell me a fun fact about space',
    max_tokens=100
)

# Print the result
print("🤖:", response.generations[0].text.strip())
