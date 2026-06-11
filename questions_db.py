def get_story_questions(story_name):
    sample_questions = {
        "nothing-but-the-truth": [
            "What is the main conflict in the story?",
            "How does the author use irony?",
            "Explain the relationship between the two brothers."
        ],
        "romeo-and-juliet": [
            "What role does fate play in the tragedy?",
            "Why is the balcony scene important?",
            "Describe Juliet’s character."
        ]
    }
    return sample_questions.get(story_name.lower(), [])


story_summaries = {
    "nothing-but-the-truth": {
        "summary": "This play explores the conflict between Sipho and his brother Themba after Apartheid. Themes include truth, reconciliation, and family loyalty.",
        "vocab": {
            "reconciliation": "the act of restoring friendly relations",
            "betrayal": "the act of being disloyal or unfaithful",
            "legacy": "something handed down from the past"
        }
    },
    "romeo-and-juliet": {
        "summary": "A tragic love story between two teenagers from feuding families in Verona. Major themes: love, fate, and conflict.",
        "vocab": {
            "feud": "a long-standing argument or conflict",
            "tragedy": "a serious drama with a sad ending",
            "banished": "forced to leave a place as punishment"
        }
    }
}

def get_story_content(story_name):
    return story_summaries.get(story_name.lower(), {"summary": "Not found", "vocab": {}})
