from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel
load_dotenv()
model1 = ChatGoogleGenerativeAI(model="gemini-pro")
model2 = ChatGoogleGenerativeAI(model="gemini-pro")


prompt1=PromptTemplate(
  template='Generate 5 short and simple notes from the following text\n{text}',
  input_variables=['text']
)
prompt2=PromptTemplate(
  template='Generate 5 short and question and answers from the following text\n{text}',
  input_variables=['text']
)
prompt3=PromptTemplate(
  template='Merge the provided notes and quiz into a single document notes\n notes->{notes} and quiz->{quiz}',
  input_variables=['notes','quiz']
)
parser=StrOutputParser()
parallel_chain=RunnableParallel({
  'notes':prompt1 | model1|parser,
  'quiz':prompt1 |model2|parser
})
merge_chain=prompt3 | model1 | parser
chain=parallel_chain|merge_chain
text="""Stack ek linear data structure hota hai jo Last In First Out (LIFO) principle follow karta hai. 
Iska matlab hai ki jo element sabse last me insert hota hai, wahi sabse pehle remove hota hai.

Stack me do main operations hote hain: push aur pop. 
Push operation ke through element stack ke top par add kiya jata hai, 
jabki pop operation stack ke top se element remove karta hai.

Stack ka use function calls, recursion, expression evaluation aur undo-redo operations me hota hai. 
Agar stack empty ho aur pop operation perform kiya jaye, to use stack underflow kehte hain. 
Agar stack full ho aur push operation perform kiya jaye, to use stack overflow kehte hain.

"""
result=chain.invoke({'text':text})
print(result)
chain.get_graph().print_ascii()