from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Please ensure it is set in the .env file.")

client = Groq(api_key=api_key)
#client = Groq()

message="What is happiness"

completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": message
        },
        {
            "role": "assistant",
            "content": "Happiness is a complex and multifaceted concept that has been debated and explored by philosophers, psychologists, and researchers for centuries. While there is no one definitive definition, happiness can be described as a positive emotional state characterized by feelings of joy, contentment, and well-being.\n\nHere are some key aspects of happiness:\n\n1. **Positive emotions**: Happiness is often associated with positive emotions such as joy, gratitude, love, and excitement. These emotions can be intense and fleeting, or they can be more subtle and enduring.\n2. **Life satisfaction**: Happiness can also involve a sense of satisfaction with one's life, including feelings of fulfillment, purpose, and meaning.\n3. **Well-being**: Happiness is often linked to physical and mental well-being, including good health, adequate sleep, and a sense of security and stability.\n4. **Resilience**: Happy people tend to be resilient, meaning they can bounce back from adversity and challenges, and maintain a positive outlook even in difficult circumstances.\n5. **Social connections**: Happiness is often associated with strong social connections, including relationships with family, friends, and community.\n\nTheories of happiness:\n\n1. **Hedonic theory**: This theory suggests that happiness comes from the pursuit of pleasure and the avoidance of pain.\n2. **Eudaimonic theory**: This theory proposes that happiness comes from living a life of purpose, meaning, and fulfillment.\n3. **Positive psychology**: This approach focuses on cultivating positive emotions, strengths, and resilience to promote happiness and well-being.\n\nFactors that contribute to happiness:\n\n1. **Genetics**: Research suggests that genetics can play a role in happiness, with some people being naturally more disposed to happiness than others.\n2. **Upbringing and environment**: Childhood experiences, family dynamics, and socioeconomic factors can all influence happiness.\n3. **Life choices**: The choices we make in life, such as our relationships, career, and lifestyle, can all impact our happiness.\n4. **Personality traits**: Certain personality traits, such as optimism, gratitude, and forgiveness, are associated with greater happiness.\n5. **Mental and physical health**: Good mental and physical health are essential for overall happiness and well-being.\n\nWays to increase happiness:\n\n1. **Practice gratitude**: Focus on the things you are thankful for, no matter how small they may seem.\n2. **Cultivate positive relationships**: Nurture relationships with supportive, loving people.\n3. **Engage in activities you enjoy**: Make time for hobbies, passions, and interests that bring you joy.\n4. **Take care of your physical and mental health**: Prioritize self-care, exercise, and relaxation techniques.\n5. **Practice mindfulness and presence**: Focus on the present moment, without judgment or distraction.\n\nRemember, happiness is a unique and personal experience, and what brings happiness to one person may not be the same for another. Ultimately, happiness is a journey, not a destination, and it requires effort, intention, and dedication to cultivate and maintain."
        }
    ],
    temperature=0.9,
    max_completion_tokens=200,
    top_p=1,
    stream=False,
    stop=None,
)

response = completion.choices[0].message.content
print(response)