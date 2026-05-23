async function sendEmail() {
    const from = document.getElementById("from").value;
    const to = document.getElementById("to").value;
    const subject = document.getElementById("subject").value;
    const body = document.getElementById("body").value;

    await fetch("/send", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            from: from,
            to: to,
            subject: subject,
            body: body
        })
    });

    document.getElementById("subject").value = "";
    document.getElementById("body").value = "";

    loadEmails();
}

async function loadEmails() {
    const response = await fetch("/emails");
    const emails = await response.json();

    const list = document.getElementById("emailList");
    list.innerHTML = "";

    emails.forEach(email => {
        const item = document.createElement("div");
        item.className = "email-item";

        item.innerHTML = `
            <strong>${email.subject}</strong>
            <span>${email.from}</span>
        `;

        item.onclick = () => showEmail(email);

        list.appendChild(item);
    });
}

function showEmail(email) {
    const viewer = document.getElementById("viewer");

    let warning = "";

    if (email.malicious) {
        warning = `
            <div class="warning">
                ⚠ Be careful with this message. This sender may be impersonating KPA or the message may contain suspicious content.
            </div>
        `;
    }

    viewer.innerHTML = `
        <div class="email-opened">

            <button class="back-button" onclick="goBack()">← Back to Inbox</button>

            <div class="email-subject-row">
                <h1>${email.subject}</h1>
                <span class="inbox-tag">Inbox</span>
            </div>

            <div class="email-meta-row">
                <div class="avatar">
                    ${email.from.charAt(0).toUpperCase()}
                </div>

                <div class="sender-details">
                    <strong>${email.from}</strong>
                    <span>to ${email.to}</span>
                </div>

                <div class="email-time">
                    Today
                </div>
            </div>

            ${warning}

            <div class="email-body">
                ${email.body.replace(/\n/g, "<br>")}
            </div>

        </div>
    `;
}

function goBack() {
    const viewer = document.getElementById("viewer");

    viewer.innerHTML = `
        <img src="/static/images/envelope.png">
        <p>Select an email to view it</p>
    `;
}

loadEmails();