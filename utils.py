from openai import OpenAI
import os

def create_client():
    client = OpenAI(
        api_key=os.environ.get("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )
    return client

def generate_itinerary(client, destination, dates, interests):
    prompt = f"""
    You are a professional travel planner. Create a detailed travel itinerary for a trip to {destination} from {dates}.
    Focus on {interests}. Include daily schedules, recommended restaurants, attractions, and travel tips.
    """
    response = client.responses.create(
        model="openai/gpt-oss-20b",
        input=prompt
    )
    return response.output_text
