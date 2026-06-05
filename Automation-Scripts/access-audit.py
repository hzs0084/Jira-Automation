from jira import JIRA
import os
from dotenv import find_dotenv, load_dotenv

dotenv_path = find_dotenv()
if dotenv_path:
    load_dotenv(dotenv_path)

def connect_to_jira(jira_server, jira_email, jira_api_token):

    try:
        jira = JIRA(server=jira_server, basic_auth=(jira_email, jira_api_token))
        print("Connected to JIRA successfully.")
        return jira
    except Exception as e:
        print(f"Failed to connect to JIRA: {e}")
        return None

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


# def get_all_issues_in_board(board_id):
#     jira = connect_to_jira(jira_server, jira_email, jira_api_token)

#     boards = jira.boards()

#     if jira:
#         print(f"JIRA board: {boards[0].name} ({board_id})")
#         # try:
#         #     issues = jira.search_issues(f'board={board_id}')
#         #     print(f"Retrieved {len(issues)} issues.")
#         #     for issue in issues:
#         #         print(f"Issue Key: {issue.key}, Summary: {issue.fields.summary}")
#         # except Exception as e:
#         #     print(f"Failed to retrieve issues: {e}")

if __name__ == "__main__":
    print("Starting JIRA connection...")

    jira_server = os.getenv("jira_server")
    jira_email = os.getenv("jira_email")
    jira_api_token = os.getenv("jira_api_token")

    get_all_boards()
    # get_all_issues_in_board(130)  
    # get_all_issues_in_board(1)  # Replace with actual board ID you want to query