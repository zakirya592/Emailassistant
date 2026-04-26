from imapclient import IMAPClient
import pyzmail
import config


def fetch_unread_emails():
    emails = []

    with IMAPClient(config.IMAP_SERVER) as server:
        server.login(config.EMAIL, config.APP_PASSWORD)
        server.select_folder("INBOX")

        messages = server.search(["UNSEEN"])

        for uid in messages:
            raw = server.fetch(uid, ["BODY[]"])
            msg = pyzmail.PyzMessage.factory(raw[uid][b"BODY[]"])

            subject = msg.get_subject()
            from_ = msg.get_addresses("from")

            if msg.text_part:
                body = msg.text_part.get_payload().decode(msg.text_part.charset)
            else:
                body = ""

            emails.append({
                "uid": uid,
                "subject": subject,
                "from": from_,
                "body": body
            })

    return emails