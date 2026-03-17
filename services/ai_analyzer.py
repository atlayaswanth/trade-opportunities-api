import google.generativeai as genai

genai.configure(api_key="AIzaSyDGDEMUQutMXTR0aH_2Ujg--j3IgO1MHt0")

model = genai.GenerativeModel("gemini-pro")

def analyze_data(sector, data):
    prompt = f"""
    Analyze the Indian {sector} sector.

    Data:
    {data}

    Generate a markdown report with:
    - Overview
    - Current trends
    - Opportunities
    - Risks
    - Conclusion
    """

    response = model.generate_content(prompt)
    return response.text
