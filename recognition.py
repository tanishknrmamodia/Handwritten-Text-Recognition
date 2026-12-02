from functools import lru_cache
from preprocessing import split_lines
MODEL_ID = 'microsoft/trocr-base-handwritten'

@lru_cache(maxsize=1)
def load_model():
    import torch
    from transformers import TrOCRProcessor, VisionEncoderDecoderModel
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    processor = TrOCRProcessor.from_pretrained(MODEL_ID)
    model = VisionEncoderDecoderModel.from_pretrained(MODEL_ID).to(device).eval()
    return processor, model, device

def recognize(image, single_line=False):
    import torch
    lines = split_lines(image, single_line)
    if not lines: return ''
    processor, model, device = load_model()
    result = []
    with torch.inference_mode():
        for line in lines:
            pixels = processor(images=line, return_tensors='pt').pixel_values.to(device)
            ids = model.generate(pixels, max_new_tokens=128, num_beams=4)
            result.append(processor.batch_decode(ids, skip_special_tokens=True)[0])
    return '\n'.join(result)
