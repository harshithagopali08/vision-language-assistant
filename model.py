from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

processor = None
model = None


def load_model():
    global processor, model

    if processor is None:
        processor = BlipProcessor.from_pretrained(
            "Salesforce/blip-image-captioning-base"
        )

    if model is None:
        model = BlipForConditionalGeneration.from_pretrained(
            "Salesforce/blip-image-captioning-base"
        )
        model.eval()


def generate_caption(image, mode="Balanced"):

    load_model()

    inputs = processor(
        images=image,
        return_tensors="pt"
    )

    if mode == "Fast":
        max_tokens = 20
        beams = 2

    elif mode == "Detailed":
        max_tokens = 60
        beams = 8

    else:
        max_tokens = 40
        beams = 5

    with torch.no_grad():

        output = model.generate(
            **inputs,
            max_new_tokens=max_tokens,
            num_beams=beams,
            early_stopping=True
        )

    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return caption.capitalize().strip()