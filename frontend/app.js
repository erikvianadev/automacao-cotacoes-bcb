const API = "http://127.0.0.1:8000/api/cotacoes/";

const dashboard = document.getElementById("dashboard");
const refreshButton = document.getElementById("refreshButton");
const usdValue = document.getElementById("usd");
const eurValue = document.getElementById("eur");

function formatCurrency(value) {
    const number = Number(value);
    return Number.isFinite(number)
        ? `R$ ${number.toFixed(2).replace(".", ",")}`
        : "--";
}

async function carregar() {
    try {
        dashboard.classList.add("loading");
        refreshButton.disabled = true;
        refreshButton.textContent = "Atualizando...";

        const response = await fetch(API);

        if (!response.ok) {
            throw new Error("Falha ao buscar cotações.");
        }

        const data = await response.json();

        usdValue.textContent = formatCurrency(data.usd);
        eurValue.textContent = formatCurrency(data.eur);
    } catch (error) {
        usdValue.textContent = "Indisponível";
        eurValue.textContent = "Indisponível";
        console.error("Erro ao carregar cotações:", error);
    } finally {
        dashboard.classList.remove("loading");
        refreshButton.disabled = false;
        refreshButton.textContent = "Atualizar cotações";
    }
}

refreshButton.addEventListener("click", carregar);
carregar();