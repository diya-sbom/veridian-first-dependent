import sys

sys.path.append("/Users/diyaarun/mira")

from langchain_memory import VeridianMemory
from langchain_adapter import LangChainAdapter
from sentinel_gatekeeper import sentinel_gatekeeper
from real_diya import RealDiya


class MIRAStub:
    def verify_state(self, payload):
        return payload.get("valid", False)

    def verify_intent(self, payload):
        return True

    def verify_post_state(self, payload):
        return True


class AFSStub:
    def commit(self, execution_result, receipt):
        print("AFS commit")


adapter = LangChainAdapter(
    mira=MIRAStub(),
    diya=RealDiya(),
    executor=None,
    afs=AFSStub(),
)

memory = VeridianMemory(adapter)

try:
    memory.save_context(
        {"input": "external app test"},
        {"output": "must pass Veridian"}
    )
    print("DEPENDENT APP: ALLOWED")
except Exception as e:
    print("DEPENDENT APP: BLOCKED")
    print(e)
