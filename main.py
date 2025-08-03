import logging
from agents import Agent, Runner, trace
from tools.aws_docs import search_aws_docs
from dotenv import load_dotenv

logging.getLogger().setLevel(logging.WARNING)


def main():
    load_dotenv()

    agent = Agent(
        name="AWS Assistant",
        instructions=(
            "あなたはAWSの専門家です。\n"
            "回答は必ずAWS公式ドキュメントに基づき、正確かつ簡潔に日本語で行ってください。\n"
            "必要であれば検索ツールを活用し、曖昧な推測は避けてください。"
        ),
        tools=[search_aws_docs],
        model="gpt-4o"  # 固定
    )

    print("🔹 AWS Assistant を起動しました。質問をどうぞ（終了するには 'exit'）")

    while True:
        try:
            user_input = input("\n🧑‍💻 あなた：").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit"]:
                print("👋 終了します。")
                break

            with trace(user_input):
                response = Runner.run_sync(agent, user_input)
                print("\n🤖 AWS Assistant（Agent）の回答:\n")
                print(response.final_output)

        except Exception as e:
            print(f"\n[エラー] {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
