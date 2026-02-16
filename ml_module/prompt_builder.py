from ml_module.prompt_templates import BASE_TEMPLATE


def build_prompt(profile, report, rag_context, config):

    # Convert retrieved context list to text
    context_text = "\n".join([item["text"] for item in rag_context])

    prompt = BASE_TEMPLATE.format(
        age=profile.age,
        tone=config["tone"],
        style=config["style"],
        explanation_level=config["explanation_level"],
        report=report,
        rag_context=context_text
    )

    return prompt
