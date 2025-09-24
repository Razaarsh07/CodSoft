from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import gradio as gr

# Load the pre-trained BLIP model and processor once, outside the function.
# This is a more efficient approach that prevents the app from reloading
# the model every time a new image is submitted.
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

def generate_caption(img, num_captions):
    """
    Generates one or more descriptive captions for a given image.

    This function uses the pre-loaded BLIP model to generate multiple captions
    by sampling different possibilities.

    Args:
        img (PIL.Image): The input image as a PIL Image object.
        num_captions (int): The number of captions to generate.

    Returns:
        str: A single string containing all the generated captions,
             each separated by a newline.
    """
    # The input img is already a PIL Image object from the Gradio interface,
    # so we can pass it directly to the processor.
    inputs = processor(img, return_tensors="pt")

    # Generate multiple captions by sampling
    out = model.generate(
        **inputs,
        num_return_sequences=num_captions,
        do_sample=True,
        top_k=50,
        max_length=50
    )
    
    # Decode the generated token IDs for each caption
    captions = [processor.decode(caption_ids, skip_special_tokens=True) for caption_ids in out]
    
    # Join the captions into a single string with newlines
    return "\n".join(captions)

# Create a Gradio interface
if name == "main":
    show = gr.Interface(
        fn=generate_caption,
        inputs=[
            # We specify type="pil" to get a PIL Image object directly
            gr.Image(label="Upload an Image", type="pil"),
            gr.Slider(minimum=1, maximum=5, step=1, value=1, label="Number of Captions")
        ],
        outputs=[gr.Text(label="Generated Captions")]
    )
    # Launch the Gradio web application
    show.launch()