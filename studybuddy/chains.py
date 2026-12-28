from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Step 1: Explain Chain
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Study Chain
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
from studybuddy.schemas import FlashcardSet, QuizSet

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )

    return result


def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly multiple-choice questions about {topic}.
        Each question must have exactly 4 options.
        correct_index must be between 0 and 3.
        """
    )

    return result.questions
from langchain_core.runnables import RunnableLambda
from studybuddy.loaders import load_all

def load_notes(inputs):
    docs = load_all(inputs["folder"])
    text = "\n\n".join(doc.page_content for doc in docs)
    return {"text": text}

summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise these study notes for a beginner in 5 bullet points:\n\n{text}"
)

summarise_chain = (
    RunnableLambda(load_notes)
    | summarise_prompt
    | llm
    | StrOutputParser()
)