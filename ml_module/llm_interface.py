from google import genai


# 🔥 HARD CODE KEY HERE (temporary)
client = genai.Client(api_key="PASTE_YOUR_KEY_HERE")


def generate_response(prompt):

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"LLM Error: {str(e)}"
