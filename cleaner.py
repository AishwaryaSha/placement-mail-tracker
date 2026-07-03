import re


def clean_email(text: str) -> str:
    """
    Clean placement emails before sending them to the LLM.
    """

    if not text:
        return ""

    # Remove quoted replies
    reply_patterns = [
        r"-----Original Message-----.*",
        r"On .*? wrote:.*",
        r"From: .*",
        r"Sent: .*",
        r"To: .*",
        r"Subject: .*"
    ]

    for pattern in reply_patterns:
        text = re.sub(
            pattern,
            "",
            text,
            flags=re.IGNORECASE | re.DOTALL
        )

    # Remove confidentiality notices
    text = re.sub(
        r"This email.*?confidential.*",
        "",
        text,
        flags=re.IGNORECASE | re.DOTALL
    )

    # Remove image placeholders
    text = re.sub(
        r"\[image:.*?\]",
        "",
        text,
        flags=re.IGNORECASE
    )

    # Remove excessive blank lines
    text = re.sub(
        r"\n\s*\n+",
        "\n\n",
        text
    )

    return text.strip()