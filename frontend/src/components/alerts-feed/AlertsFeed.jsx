import React from "react";
import "./alertsFeed.css";

function AlertsFeed({ alerts }) {
  return (
    <div className="alerts-feed-container">
      <h3>Recent Alerts</h3>

      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr style={{ background: "#f4f4f4" }}>
            <th className="cellStyle">Sensor</th>
            <th className="cellStyle">Metric</th>
            <th className="cellStyle">Value</th>
            <th className="cellStyle">Severity</th>
            <th className="cellStyle">Time</th>
          </tr>
        </thead>

        <tbody>
          {alerts.length > 0 ? (
            alerts.map((alert) => (
              <tr key={alert.id}>
                <td className="cellStyle">Sensor-{alert.sensor_id}</td>

                <td className="cellStyle">{alert.metric}</td>

                <td className="cellStyle">{alert.value.toFixed(2)}</td>

                <td
                  style={{
                    color:
                      alert.severity === "critical"
                        ? "red"
                        : alert.severity === "warning"
                          ? "orange"
                          : "green",
                  }}
                  className="cellStyle"
                >
                  {alert.severity}
                </td>

                <td className="cellStyle">
                  {new Date(alert.timestamp).toLocaleString()}
                </td>
              </tr>
            ))
          ) : (
            <tr>
              <td colSpan="5" style={{ textAlign: "center", padding: "10px" }}>
                No Alerts Available
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}

export default AlertsFeed;
