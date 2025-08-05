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
classifier = "pulmonary_hypoinflation"
radiology_finding = ("Patient Name : Aria Davis, Date of study: Sep 28, 2024"
"7 images are provided for review"
"There are no previous radiographs for comparison."
"Pulmonary parenchyma: A minimal to mild diffuse interstitial pattern is present.  The lungs are hypoinflated."
"Pulmonary vasculature: The pulmonary vasculature is subjectively normal in size and tapers in the periphery of the lungs."
"Cardiac silhouette: The cardiac silhouette is normal in size and shape."
"Mediastinum: The cranial mediastinum is symmetrically widened in the ventrodorsal image, without obvious increased soft tissue in the lateral images."
"Trachea: The trachea is normal."
"Esophagus: The esophagus is not well-identified."
"Pleural space: The pleural space is normal."
"Liver: The liver is mildly small with cranial displacement of the gastric axis."
"Spleen: The spleen is normal in size with smooth margins and homogeneous soft tissue."
"Kidneys: The kidneys are partially obscured without obvious enlargement or mineral."
"Retroperitoneum: Retroperitoneal detail is adequate."
"Urinary bladder/Urethra: The urinary bladder is normal in size, homogeneous soft tissue, and smoothly marginated."
"Reproductive:  No obvious uterine horn enlargement or obvious increased soft tissue in the region of the uterine stump."
"Peritoneum: Peritoneal detail is adequate."
"Gastrointestinal tract: The stomach contains a moderate volume of gas and soft tissue material.   The stomach is within normal limits for size."
"The small intestine contains mild gas with a subjectively uniform population for size. "
"The colon contains moderate gas and mild soft tissue material. The colon is within normal limits for size.  "

"Musculoskeletal: Multiple prominent nipples are present and these superimpose over the caudal lung/cranial abdomen in the ventrodorsal image.  A fat opaque, broad-based nodule arises from the mid-ventral abdominal body wall.  Multiple metal staples are in the ventral abdominal body wall adjacent to the fat opaque nodule.   Bilateral stifle osteoarthrosis is present. The remaining included musculoskeletal structures are normal.")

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