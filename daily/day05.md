\# Day 5 – Structured Output: Flashcards and Quizzes



\## What I Learned

\- Difference between free text and structured output.

\- Pydantic models and Field descriptions.

\- Using LangChain's `with\_structured\_output()`.

\- Validating model-generated data using Pydantic.

\- Generating flashcards and multiple-choice quizzes.



\## Implementation



\### 1. Flashcards

Created `Flashcard` and `FlashcardSet` Pydantic models.



Generated 5 beginner-friendly flashcards about Prompt Templates.



\### 2. Quiz

Created `QuizQuestion` and `QuizSet` models.



Generated 3 multiple-choice questions, each with 4 options.



Validated the correct answer index between 0 and 3.



\### 3. Quiz Results

\- Question 1: Correct

\- Question 2: Correct

\- Question 3: Correct

\- Final Score: 3/3



\## Files Created or Updated

\- `studybuddy/schemas.py`

\- `studybuddy/chains.py`

\- `test\_day05.py`

\- `daily/day05.md`



\## Conclusion

Today, I learned how to generate structured data using Pydantic and LangChain. I successfully built a flashcard generator and an interactive quiz system.



\*\*Day 5 completed successfully!\*\*

