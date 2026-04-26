from llm import generate_reply

fake_email = """
Hi,

Can you send me the project update by tomorrow?
Also let me know if you're available for a quick call.

Thanks
"""

reply = generate_reply(fake_email)

print("\n=== TEST EMAIL ===")
print(fake_email)

print("\n=== AI REPLY ===")
print(reply)