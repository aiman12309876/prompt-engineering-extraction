import google.generativeai as genai
import json

genai.configure(api_key="YOUR_API_KEY_HERE")
model = genai.GenerativeModel("gemini-1.5-pro")

def extract_data_zero_shot(text):
    prompt = f"""
You are a data extraction assistant. Your task is to extract specific information from unstructured text and return it in valid JSON format.

Instructions:
- Extract the following fields: Name, Age, City, Occupation, Email, Phone
- If a field is not present, use null
- Return ONLY valid JSON. No extra text, no explanations, no conversational filler.

Delimiters:
### START OF RAW DATA ###
{text}
### END OF RAW DATA ###

Output JSON:
"""

    response = model.generate_content(prompt)
    return response.text

def extract_data_few_shot(text):
    prompt = f"""
You are a data extraction assistant. Your task is to extract specific information from unstructured text and return it in valid JSON format.

Instructions:
- Extract the following fields: Name, Age, City, Occupation, Email, Phone
- If a field is not present, use null
- Return ONLY valid JSON. No extra text, no explanations, no conversational filler.

Examples:

Example 1:
Input: "Hi, I am Ali Khan. I am 28 years old and live in Lahore. I work as a Software Engineer. You can reach me at ali.khan@gmail.com or call 0300-1234567."
Output:
{{"Name": "Ali Khan", "Age": 28, "City": "Lahore", "Occupation": "Software Engineer", "Email": "ali.khan@gmail.com", "Phone": "0300-1234567"}}

Example 2:
Input: "My name is Sara Ahmed. I am 24 and I live in Islamabad. I am a student. My email is sara.ahmed@yahoo.com."
Output:
{{"Name": "Sara Ahmed", "Age": 24, "City": "Islamabad", "Occupation": "Student", "Email": "sara.ahmed@yahoo.com", "Phone": null}}

Now extract data from this text:

Delimiters:
### START OF RAW DATA ###
{text}
### END OF RAW DATA ###

Output JSON:
"""

    response = model.generate_content(prompt)
    return response.text

def clean_json_output(raw_output):
    try:
        cleaned = raw_output.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        return json.loads(cleaned.strip())
    except:
        return {"error": "Failed to parse JSON", "raw": raw_output}

def main():
    print("\n" + "=" * 60)
    print("PROMPT ENGINEERING - DATA EXTRACTION".center(60))
    print("=" * 60)

    sample_text = """
    My name is Aiman Zahoor. I am 22 years old and I live in Islamabad.
    I am an AI student at PMAS-Arid Agriculture University.
    You can email me at aimanzahoor87@gmail.com or call me at 0313-7661020.
    """

    print("\n[1] Raw Input Text:")
    print("-" * 60)
    print(sample_text)
    print("-" * 60)

    print("\n[2] Zero-Shot Extraction:")
    print("-" * 60)
    zero_shot_output = extract_data_zero_shot(sample_text)
    print(zero_shot_output)
    print("-" * 60)

    print("\n[3] Few-Shot Extraction:")
    print("-" * 60)
    few_shot_output = extract_data_few_shot(sample_text)
    print(few_shot_output)
    print("-" * 60)

    print("\n[4] Cleaned JSON Outputs:")
    print("-" * 60)

    try:
        zero_shot_json = clean_json_output(zero_shot_output)
        print("\nZero-Shot JSON:")
        print(json.dumps(zero_shot_json, indent=2))
    except:
        print("Zero-Shot: Failed to parse JSON")

    try:
        few_shot_json = clean_json_output(few_shot_output)
        print("\nFew-Shot JSON:")
        print(json.dumps(few_shot_json, indent=2))
    except:
        print("Few-Shot: Failed to parse JSON")

    print("\n" + "=" * 60)
    print("EXTRACTION COMPLETE".center(60))
    print("=" * 60)

if __name__ == "__main__":
    main()