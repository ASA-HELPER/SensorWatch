import React from "react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  CartesianGrid,
} from "recharts";

function SensorChart({ data }) {
  return (
    <div>
      <h3>Live Sensor Chart</h3>

      <LineChart width={800} height={300} data={data}>
        <CartesianGrid strokeDasharray="3 3" />

        <XAxis
          dataKey="timestamp"
          tickFormatter={(t) => new Date(t).toLocaleTimeString()}
        />

        <YAxis />

        <Tooltip />

        <Legend />

        <Line type="monotone" dataKey="temperature" stroke="#ff7300" />

        <Line type="monotone" dataKey="pressure" stroke="#387908" />

        <Line type="monotone" dataKey="flow_rate" stroke="#8884d8" />
      </LineChart>
    </div>
  );
}

export default SensorChart;
