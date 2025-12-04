function renderTrendCharts(data) {
    // data: [ [date, steps, hr, sleep], ... ]
    const labels = data.map(r => r[0]);
    const steps = data.map(r => r[1]);
    const ctx = document.getElementById('stepsChart').getContext('2d');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Steps',
                    data: steps,
                    borderColor: '#4CAF50',
                    tension: 0.2,
                    fill: false,
                    pointRadius: 3
                }
            ]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}
