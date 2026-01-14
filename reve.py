import requests
import json
import base64

REVE_API_KEY = "papi.0a2ff56f-0d62-4e30-81ce-b4e781d9f1a2.V1c7Mm8OvBT9T5tXRAmZqhRTViCVOo4l"

headers = {
    "Authorization": f"Bearer {REVE_API_KEY}", 
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def generate_reve_image(
    prompt,
    aspect_ratio="16:9",
    version="latest",
    save_json="reve_output.json",
    save_image="reve_image.png"
):
    payload = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "version": version
    }

    try:
        response = requests.post(
            "https://api.reve.com/v1/image/create",
            headers=headers,
            json=payload
        )
        response.raise_for_status()

        result = response.json()

        # Save JSON response
        if save_json:
            with open(save_json, "w") as f:
                json.dump(result, f, indent=4)

        print(f"Request ID: {result.get('request_id')}")
        print(f"Credits used: {result.get('credits_used')}")
        print(f"Credits remaining: {result.get('credits_remaining')}")

        # Convert base64 image to PNG
        if result.get("image"):
            try:
                image_data = base64.b64decode(result["image"])

                if save_image:
                    with open(save_image, "wb") as img_file:
                        img_file.write(image_data)

                print(f"Image saved to {save_image}")
            except Exception as e:
                print(f"Failed to decode base64 image: {e}")

        if result.get("content_violation"):
            print("Warning: Content policy violation detected")
        else:
            print("Image generated successfully")

        return result

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Failed to parse response: {e}")
        return None



#result = generate_reve_image("A human who sleep on grass")