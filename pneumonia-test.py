import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv() 

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI()


# Load the prompt config file
with open('classifier_prompts.json', 'r') as f:
    prompts = json.load(f)

# Example test input
classifier = "pneumonia"
radiology_finding = ("Orthogonal views of the thorax are provided: Thorax:  There is marked cervical tracheal collapse. Cardiac silhouette has a normal shape and size, shifted to the left hemithorax. "
 "Pulmonary vessels are within normal limits of size and shape.  Pulmonary parenchyma shows focal alveolar pulmonary pattern cranioventrally located in the LL view, likely in the right cranial lung lobe. No signs of pulmonary nodules/masses."
 " Pleural space, mediastinum, diaphragm and thoracic wall within normal limits.")

finding_negative = ("Opposite lateral and VD views of the thorax and neck are provided. No laryngeal or tracheal abnormalities are identified. No pulmonary infiltrates or bronchial thickening are seen."
 "The heart is at the upper end of normal size range. Subtle bulges can be seen in the area of the left and right atrium but the appearance is subtle and equivocal. Vertebral Heart Score is 10.9, at the upper end of acceptable range for breed. Pulmonary vessels are normal. The cranial abdomen is unremarkable."
 " Mild chronic remodeling changes are present involving the shoulders."
)

# Get the prompt for this classifier
prompt_dict = {}
for item in prompts:
    prompt_dict.update(item)
raw_prompt = prompt_dict[classifier]

# Format the prompt with the actual finding
final_prompt = raw_prompt.replace("{finding_text}", radiology_finding.strip())

# Print final prompt (or send to your model)
print("\n--- Prompt to Send to Model ---\n")
print(final_prompt)

response = client.chat.completions.create(
       model="gpt-3.5-turbo",
    messages=[
       { 
           "role": "user",
            "content": final_prompt
        }
    ]
)
output = response.choices[0].message.content.strip()
print("\n--- GPT Output ---\n")
print(output)