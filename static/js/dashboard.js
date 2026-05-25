fetch("/api/dashboard/chart")
    .then(res => res.json())
    .then(data => {
        const resourceChart = echarts.init(document.getElementById("resourceChart"));
        const bandwidthChart = echarts.init(document.getElementById("bandwidthChart"));

        resourceChart.setOption({
            tooltip: { trigger: "axis" },
            legend: {
                data: ["CPU", "内存"],
                textStyle: { color: "#cbd5e1" }
            },
            grid: {
                left: "3%",
                right: "4%",
                bottom: "3%",
                containLabel: true
            },
            xAxis: {
                type: "category",
                data: data.time,
                axisLabel: { color: "#94a3b8" }
            },
            yAxis: {
                type: "value",
                axisLabel: { color: "#94a3b8" }
            },
            series: [
                {
                    name: "CPU",
                    type: "line",
                    smooth: true,
                    data: data.cpu
                },
                {
                    name: "内存",
                    type: "line",
                    smooth: true,
                    data: data.memory
                }
            ]
        });

        bandwidthChart.setOption({
            tooltip: { trigger: "axis" },
            grid: {
                left: "3%",
                right: "4%",
                bottom: "3%",
                containLabel: true
            },
            xAxis: {
                type: "category",
                data: data.time,
                axisLabel: { color: "#94a3b8" }
            },
            yAxis: {
                type: "value",
                axisLabel: { color: "#94a3b8" }
            },
            series: [
                {
                    name: "带宽",
                    type: "bar",
                    data: data.bandwidth
                }
            ]
        });

        window.addEventListener("resize", () => {
            resourceChart.resize();
            bandwidthChart.resize();
        });
    });