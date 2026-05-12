import graph
from langchain_core.messages import HumanMessage 

def do_sample():
    workflow = graph.build_graph()
    result = workflow.invoke({
        "user_input": "What is retrieval augmented generation?",
        "messages": [HumanMessage(content="What is retrieval augmented generation?")]
    })
    print(f"Route taken: {result['route']}")
    print(f"Response: {result['final_response']}")

if __name__ == '__main__':
    do_sample()

