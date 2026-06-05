from jira import JIRA
import os
from dotenv import find_dotenv, load_dotenv

"""
Loads the JIRA server URL, email, and API token from environment variables and connects to the JIRA instance.
"""

dotenv_path = find_dotenv()
if dotenv_path:
    load_dotenv(dotenv_path)

"""
Connects to the JIRA instance using the provided server URL, email, and API token. If the connection is successful, it returns a JIRA client object; otherwise, it prints an error message and returns None.
"""

def connect_to_jira(jira_server, jira_email, jira_api_token):

    try:
        jira = JIRA(server=jira_server, basic_auth=(jira_email, jira_api_token))
        print("Connected to JIRA successfully.")
        return jira
    except Exception as e:
        print(f"Failed to connect to JIRA: {e}")
        return None

"""Retrieves all boards from the JIRA instance and prints their IDs and names. If a board with the name "VSA board" is found, it retrieves all issues in that board."""

def get_all_boards():
    jira = connect_to_jira(jira_server, jira_email, jira_api_token)
    if jira:
        try:
            boards = jira.boards()
            print(f"Retrieved {len(boards)} boards.")
            for board in boards:
                # if board.name == "VSA board" or board.name == "HR board" or board.name == "INV board":
                if board.name == "VSA board":
                    VSA_board_id = board.id
                    get_all_issues_in_board(VSA_board_id)
                # elif board.name == "HR board":
                #     HR_board_id = board.id
                #     get_all_issues_in_board(HR_board_id)
                # elif board.name == "INV board":
                #     INV_board_id = board.id
                #     get_all_issues_in_board(INV_board_id)
                else:                    
                    continue
                    # print(f"Board ID: {board.id}, Name: {board.name}")
                    get_all_issues_in_board(board.id)
        except Exception as e:
            print(f"Failed to retrieve boards: {e}")

"""Retrieves all issues from a specified JIRA board and prints their keys and summaries. If the retrieval fails, it prints an error message."""

def get_all_issues_in_board(board_id):
    jira = connect_to_jira(jira_server, jira_email, jira_api_token)

    if jira:
        print(f"JIRA board: {board_id}")
        try:
            issues = jira.search_issues(f'board={board_id}')
            print(f"Retrieved {len(issues)} issues.")
            for issue in issues:
                print(f"Issue Key: {issue.key}, Summary: {issue.fields.summary}")
        except Exception as e:
            print(f"Failed to retrieve issues: {e}")


"""
Get the details of the Access Audit issue (TTD-1229) and print its key, summary, and description. If the retrieval fails, it prints an error message.
"""

def get_adobe_access_audit_issue():
    jira = connect_to_jira(jira_server, jira_email, jira_api_token)

    if jira:
        try:
            issues = jira.issue('TTD-1229', fields='summary,description')
            print(f"Issue Key: {issues.key}, Summary: {issues.fields.summary}, Description: {issues.fields.description}")
        except Exception as e:
            print(f"Failed to retrieve Access Audit issues: {e}")


"""The main function of the script that initializes the JIRA connection and retrieves all boards."""

if __name__ == "__main__":
    print("Starting JIRA connection...")

    jira_server = os.getenv("jira_server")
    jira_email = os.getenv("jira_email")
    jira_api_token = os.getenv("jira_api_token")

    # get_all_boards()
    # get_all_issues_in_board(130)  
    # get_all_issues_in_board(1)  # Replace with actual board ID you want to query
    get_adobe_access_audit_issue()

    