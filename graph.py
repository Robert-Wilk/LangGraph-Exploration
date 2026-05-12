from langgraph.graph import START, END, StateGraph

from state.AssistantState import AssistantState
from agents.ReflexAgent import ReflexAgent
from agents.RouterAgent import RouterAgent

# agent defs
reflex_agent = ReflexAgent()
router_agent = RouterAgent()

# build graph
def build_graph():
    # add nodes
    graph_builder = StateGraph(AssistantState)
    graph_builder.add_node('reply', reflex_agent)
    graph_builder.add_node('router', router_agent)

    # add edges
    graph_builder.add_edge(START, 'router')
    graph_builder.add_conditional_edges('router', RouterAgent.route, {'reply': 'reply'})
    graph_builder.add_edge('reply', END)

    # compile
    return graph_builder.compile()