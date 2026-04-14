from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

from backend.parser.social_parser import parse_social_link
from backend.parser.dataset_parser import parse_dataset
from backend.agents.goal_agent import GoalBasedAgent
from backend.agents.utility_agent import UtilityBasedAgent
from backend.agents.agent_logger import AgentLogger
from backend.ai_modules import sentiment, toxicity, topics, spam, engagement



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(input_url: str = Form(None), file: UploadFile = None):

    logger = AgentLogger()

    if input_url:
        comments = parse_social_link(input_url)
    elif file:
        comments = await parse_dataset(file)
    else:
        comments = ["No input provided"]

    logger.log("Data collected", len(comments))

    goal_agent = GoalBasedAgent()
    goals = goal_agent.generate_goals(comments)
    logger.log("Goals generated", goals)

    results = {}

    if "sentiment" in goals:
        results["sentiment"] = sentiment.analyze(comments)

    if "toxicity" in goals:
        results["toxicity"] = toxicity.analyze(comments)

    if "topics" in goals:
        results["topics"] = topics.extract(comments)

    if "spam" in goals:
        results["spam"] = spam.detect(comments)

    results["engagement"] = engagement.calculate(comments)

    utility_agent = UtilityBasedAgent()
    final_results, utility_scores = utility_agent.optimize(results)

    logger.log("Utility scores", utility_scores)

    return {
        "final_results": final_results,
        "agent_workings": logger.export()
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "AI Social Media Parsing API is running"}
