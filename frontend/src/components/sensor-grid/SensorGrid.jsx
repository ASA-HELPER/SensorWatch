import React from "react";
import "./sensor.css";

function SensorGrid({ sensors }) {
  const getColor = (status) => {
    if (status === "green") return "green";
    if (status === "yellow") return "orange";
    if (status === "red") return "red";

    return "gray";
  };

  return (
    <div>
      <h3>Sensor Status</h3>

      <div className="sensor-grid-container">
        {sensors.length > 0 ? (
          sensors.map((sensor) => (
            <div
              key={sensor.id}
              style={{
                background: getColor(sensor.status),
              }}
              className="sensor-grid-item"
            >
              {sensor.name}
            </div>
          ))
        ) : (
          <h4>No Sensor Available</h4>
        )}
      </div>
    </div>
  );
}

export default SensorGrid;
