import React, { useEffect, useRef, useState } from "react";
import { fetchSensors, fetchAlerts, fetchReadings } from "./api/api";
import { AlertsFeed, Filters, SensorChart, SensorGrid } from "./components";

function App() {
  const [sensors, setSensors] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [liveData, setLiveData] = useState([]);
  const [chartData, setChartData] = useState([]);

  const [selectedSensor, setSelectedSensor] = useState("");
  const [fromTime, setFromTime] = useState("");
  const [toTime, setToTime] = useState("");

  const wsRef = useRef(null);

  useEffect(() => {
    fetchSensors().then((res) => setSensors(res.data));
    fetchAlerts().then((res) => setAlerts(res.data));
  }, []);

  useEffect(() => {
    fetchReadings(selectedSensor, fromTime, toTime).then((res) => {
      setChartData(res.data);
    });
  }, [selectedSensor, fromTime, toTime]);

  useEffect(() => {
    if (wsRef.current) return;

    const ws = new WebSocket("ws://localhost:8000/ws/live");
    wsRef.current = ws;

    ws.onopen = () => {
      console.log("WebSocket Connected");
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      if (data.type === "reading") {
        setLiveData((prev) => {
          const updated = [...prev, data];
          return updated.slice(-100);
        });
      }

      if (data.type === "alert") {
        setAlerts((prev) => {
          const updated = [data, ...prev];
          return updated.slice(0, 10);
        });
      }
    };

    ws.onerror = (err) => {
      console.log("WebSocket error", err);
    };

    ws.onclose = () => {
      console.log("WebSocket closed");
    };
  }, []);

  const isFilterActive = selectedSensor || fromTime || toTime;
  const chartDisplayData = isFilterActive ? chartData : liveData;

  return (
    <div style={{ padding: 20 }}>
      <h1>SensorWatch Dashboard</h1>

      <Filters
        sensors={sensors}
        setSelectedSensor={setSelectedSensor}
        setFromTime={setFromTime}
        setToTime={setToTime}
      />

      <SensorChart data={chartDisplayData} />

      <SensorGrid sensors={sensors} />

      <AlertsFeed alerts={alerts} />
    </div>
  );
}

export default App;
