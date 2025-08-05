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
classifier = "perihilar_infiltrate"
radiology_finding = ("Opposite lateral and VD views of the thorax and abdomen are provided. There are eight images total." 
 "The cardiac silhouette is moderately enlarged with rounded shape. There is a moderate to severe diffuse interstitial pattern. "
"There is ill defined increased opacity around the pulmonary hilus and in the cranial thorax. " 
"The cranial mediastinum is widened. In the VD thorax views, there is a smoothly marginated dome-shaped opacity along the lateral margin of the thoracic cavity "
"at the level of the seventh rib suspected to represent a subpleural nodule. There is subtle opacity suspected to represent periosteal response associated with the lateral aspect of the rib in this area." 
 "The abdomen is distended, with a moderate reduction in serosal detail. The organs still appear to be within normal size and shape limits. No mass lesions are identified."
 "There is moderate spondylosis involving the lumbosacral junction. No destructive bone lesions are seen.")

finding_negative = (
    "Study: Thoracic radiography: three images dated September 29, 2024. "
    "A right lateral projection of the abdomen is also present in the study. "
    "Findings: The cardiac silhouette is normal in size and shape. The pulmonary vasculature is normal in size. "
    "There is a mild generalized bronchointerstitial pulmonary pattern. No pulmonary nodules or masses are present. "
    "On the VD view, there is a thin pleural fissure line between the right cranial and middle lung lobes. "
    "There is no intrathoracic lymphadenopathy. "
    "There is mild T12-T13 spondylosis deformans. "
    "There is a small soft tissue opaque nodule in the subcutaneous tissues of the caudodorsal cervical region. "
    "Comments: Please see the other submission for interpretation of the abdomen."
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