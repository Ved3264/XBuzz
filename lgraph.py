from langgraph.graph import START, END, StateGraph
from typing import TypedDict, Annotated, List
from langgraph.checkpoint.memory import MemorySaver
from twitt_genrate import generate_tweets
from review_twitt import review_tweets
from final_twitt import final_twit
from langgraph.graph.message import add_messages
from type import TweetReviewResult, TweetGenerationResult, FinalReleaseResult

class State(TypedDict):
    messages: Annotated[list, add_messages]
    topics_data: str
    tweet_list: List[str]
    final_twit: List[str]  

memory = MemorySaver()

def node1(state: State):
    gen_str = generate_tweets(state["topics_data"])  # Expected to return a list of strings
    return {
        "messages": [{"role": "assistant", "content": gen_str}],
        "tweet_list": gen_str
    }

def node2(state: State):
    review_result: TweetReviewResult = review_tweets(state["tweet_list"])
    return {
        "messages": [{"role": "assistant", "content": review_result.model_dump_json()}],
        "final_twit": review_result.tweets
    }

def node3(state: State):
    final_result: FinalReleaseResult = final_twit(state["final_twit"])
    return {
        "messages": [{"role": "assistant", "content": final_result}]
    }

graph = StateGraph(State)

graph.add_node("twit_genrator", node1)
graph.add_node("twit_reviewer", node2)
graph.add_node("finalcontent", node3)

def status_reviewr(state: State):
    review_result = TweetReviewResult.model_validate_json(state["messages"][-1].content)
    if any(r.status == "NEEDS_IMPROVEMENT" for r in review_result.reviews):
        return "needs_improvement"
    return "ok"

graph.add_edge(START, "twit_genrator")
graph.add_edge("twit_genrator", "twit_reviewer")
graph.add_conditional_edges(
    "twit_reviewer",
    status_reviewr,
    {"ok": "finalcontent", "needs_improvement": "twit_genrator"}
)
graph.add_edge("finalcontent", END)

app = graph.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "chat-1"}}
state1 = app.invoke({"topics_data": "Highway Infrastructure IPO"}, config)
print("First run:", state1)