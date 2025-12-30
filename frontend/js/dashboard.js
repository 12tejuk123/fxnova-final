// Check Auth first
if (!localStorage.getItem('token')) {
    window.location.href = 'login.html';
}

document.addEventListener('DOMContentLoaded', async () => {
    try {
        // 1. Fetch User Data
        const userRes = await api.get('/dashboard/');
        const user = userRes.data;

        document.getElementById('user-email').textContent = user.email;
        document.getElementById('kyc-status').textContent = user.kyc_status;
        document.getElementById('kyc-badge').className = `badge badge-${user.kyc_status}`;

        // 2. Fetch Rates (Mocked for now or use /api/rates)
        const rateRes = await api.get('/rates');
        document.getElementById('usd-inr').textContent = `₹${rateRes.data.USD_INR}`;

    } catch (err) {
        console.error("Dashboard Load Error", err);
    }
});

async function getQuote() {
    const amount = document.getElementById('amount').value;
    if (!amount) return;

    try {
        const res = await api.get(`/quote?amount=${amount}`);
        const data = res.data;

        document.getElementById('quote-result').style.display = 'block';
        document.getElementById('quote-summary').innerHTML = `
            <div class="quote-row"><span>Rate:</span> <strong>${data.fx_rate}</strong></div>
            <div class="quote-row"><span>Fee:</span> <strong>₹${data.fee}</strong></div>
            <div class="quote-row"><span>You Get:</span> <strong style="color: var(--accent)">$${data.amount_in_usd}</strong></div>
            <div class="quote-row"><span>Arrives:</span> <strong>${data.delivery_time}</strong></div>
        `;
    } catch (err) {
        alert("Error fetching quote");
    }
}

async function sendMoney() {
    const amount = document.getElementById('amount').value;
    if (!amount) return;

    const btn = document.getElementById('send-btn');
    btn.disabled = true;
    btn.textContent = "Processing...";

    try {
        const res = await api.post('/transfer', { amount_in_inr: parseFloat(amount) });
        const txnId = res.data.txn_id;

        // Start Tracking
        window.location.href = `track.html?id=${txnId}`;

    } catch (err) {
        alert(err.response?.data?.detail || "Transfer Failed");
        btn.disabled = false;
        btn.textContent = "Send Money";
    }
}
