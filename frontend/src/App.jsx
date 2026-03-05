import React, { useEffect, useState } from "react";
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
    const ws = new WebSocket("ws://127.0.0.1:8000/ws/live");

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      setLiveData((prev) => {
        const updated = [...prev, data];
        return updated.slice(-100);
      });
    };

    return () => ws.close();
  }, []);

  const filteredData = liveData.filter((d) => {
    if (selectedSensor && Number(selectedSensor) !== d.sensor_id) {
      return false;
    }

    if (fromTime && new Date(d.timestamp) < new Date(fromTime)) {
      return false;
    }

    if (toTime && new Date(d.timestamp) > new Date(toTime)) {
      return false;
    }

    return true;
  });

  return (
    <div style={{ padding: 20 }}>
      <h1>SensorWatch Dashboard</h1>

      <Filters
        sensors={sensors}
        setSelectedSensor={setSelectedSensor}
        setFromTime={setFromTime}
        setToTime={setToTime}
      />

      <SensorChart data={chartData} />

      <SensorGrid sensors={sensors} />

      <AlertsFeed alerts={alerts} />
    </div>
  );
}

export default App;
