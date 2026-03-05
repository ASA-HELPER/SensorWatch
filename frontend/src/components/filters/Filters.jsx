import React from "react";
import "./filters.css";

function Filters({ sensors, setSelectedSensor, setFromTime, setToTime }) {
  return (
    <div className="filters-container">
      <select
        onChange={(e) => setSelectedSensor(e.target.value)}
        className="filter-input"
      >
        <option value="" className="select-option">
          All Sensors
        </option>

        {sensors.map((s) => (
          <option key={s.id} value={s.id} className="select-option">
            {s.name}
          </option>
        ))}
      </select>

      <input
        type="datetime-local"
        onChange={(e) => setFromTime(e.target.value)}
        className="filter-input"
      />

      <input
        type="datetime-local"
        onChange={(e) => setToTime(e.target.value)}
        className="filter-input"
      />
    </div>
  );
}

export default Filters;
