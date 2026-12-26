from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly study helper for beginners. "
        "Encourage the learner. Explain topics clearly and simply. "
        "At the end of explanations, ask one short "
        "check-your-understanding question."
    )
)


def chat(history, user_text):

    if not history:
        history = [SYSTEM_MESSAGE]

    updated_history = history + [
        HumanMessage(content=user_text)
    ]

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    updated_history = [updated_history[0]] + updated_history[-4:]

    return reply.content, updated_history