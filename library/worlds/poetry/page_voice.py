"""Generate the poet's words directly inside a one-line field, with no starter words."""

import json
from functools import partial


def page_words(seat, verse_prompt, question, rng, *, fallback):
    if question:
        return fallback(verse_prompt, question, rng)
    request = verse_prompt + "\nReturn a JSON object with one string field called line."
    if seat.name == "DeepSeek":
        encoded = (
            "<｜begin▁of▁sentence｜><｜User｜>"
            + request
            + "<｜Assistant｜><think>\n\n</think>\n\n"
        )
    else:
        encoded = seat.tokenizer.apply_chat_template(
            [{"role": "user", "content": request}],
            tokenize=False,
            add_generation_prompt=True,
        )
    prefix = '{"line":"'
    inputs = seat.tokenizer(
        encoded + prefix, return_tensors="pt", add_special_tokens=False
    )
    with seat.torch.random.fork_rng(devices=[]), seat.torch.inference_mode():
        seat.torch.manual_seed(rng.randrange(2**31))
        out = seat.model.generate(
            **inputs,
            max_new_tokens=56,
            do_sample=True,
            temperature=0.84,
            top_p=0.92,
            pad_token_id=seat.tokenizer.eos_token_id,
        )
    tail = seat.tokenizer.decode(
        out[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True
    )
    # A complete string can be decoded even when the small model omits the closing brace.
    try:
        value, _ = json.JSONDecoder().raw_decode('"' + tail)
        return value if isinstance(value, str) else ""
    except ValueError:
        return ""


def page_voices(seats):
    for seat in seats.values():
        seat.speak = partial(page_words, seat, fallback=seat.speak)
    return seats
