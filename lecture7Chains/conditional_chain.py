from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from typing import Literal
load_dotenv()
model=ChatGoogleGenerativeAI()
parser=StrOutputParser()
class Feedback(BaseModel):
  sentiment: Literal['positive','negative']=Field(description='Give the sentiment of the feedback')
parser2=PydanticOutputParser(pydantic_object=Feedback)
prompt1=PromptTemplate(
  template='Classify the sentiment of the following feedback as positive or negative\n{format_instruction}\nFeedback: {feedback}',
  input_variables=['feedback'],
  partial_variables={'format_instruction':parser2.get_format_instructions()}
)
classifier_chain=prompt1 | model |parser2
result=classifier_chain.invoke({'feedback':'This is a terrible smartphone'}).sentiment
print(result)