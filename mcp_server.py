from mcp.server.fastmcp import FastMCP
from tools_postgreSQL.assessment_tools import get_assessment_item_logic

mcp = FastMCP("CounselAI")


import tools_postgreSQL.branch_change_info
import tools_postgreSQL.get_admission_chances
import tools_postgreSQL.get_colleges
import tools_postgreSQL.number_of_seats_reserved

import tools_pinecone.find_similar_college
import tools_pinecone.find_your_interests


@mcp.tool()
def fetch_diagnosis_data(question_id: int) -> dict:
    return get_assessment_item_logic(question_id)


if __name__ == "__main__":
    mcp.run(transport='stdio')