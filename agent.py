import re
from catalogue import get_catalogue_summary

def generate_reply(messages):
    user_msg = messages[-1].content.lower()
    catalogue = get_catalogue_summary()

   
    if "hiring" in user_msg and ("java" not in user_msg and ".net" not in user_msg):
        return {
            "reply": "Sure. What role or technical skill are you hiring for? (e.g. Java, .NET, Git)",
            "recommendations": [],
            "end_of_conversation": False
        }

    recommendations = []


    if "java" in user_msg:
        for item in catalogue:
            if "java" in item["name"].lower():
                recommendations.append({
                    "name": item["name"],
                    "url": item["url"],
                    "test_type": item["test_type"]
                })


    elif ".net" in user_msg or "net" in user_msg:
        for item in catalogue:
            if ".net" in item["name"].lower():
                recommendations.append({
                    "name": item["name"],
                    "url": item["url"],
                    "test_type": item["test_type"]
                })


    elif "git" in user_msg:
        for item in catalogue:
            if "git" in item["name"].lower():
                recommendations.append({
                    "name": item["name"],
                    "url": item["url"],
                    "test_type": item["test_type"]
                })


    elif "personality" in user_msg:
        for item in catalogue:
            if item["test_type"] == "P":
                recommendations.append({
                    "name": item["name"],
                    "url": item["url"],
                    "test_type": item["test_type"]
                })


    recommendations = recommendations[:10]

    if recommendations:
        return {
            "reply": "Here are recommended SHL assessments.",
            "recommendations": recommendations,
            "end_of_conversation": True
        }

    return {
        "reply": "I can only help with SHL assessment recommendations. Please specify a role or skill.",
        "recommendations": [],
        "end_of_conversation": False
    }