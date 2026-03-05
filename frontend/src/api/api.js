import axios from "axios";
import { API } from "../constants/api-constants";

export const fetchSensors = () => axios.get(`${API}/sensors`);

export const fetchAlerts = () => axios.get(`${API}/alerts`);

export const fetchReadings = (sensorId, from, to) => {
  const params = {};

  if (sensorId) params.sensor_id = sensorId;
  if (from) params.from = from;
  if (to) params.to = to;

  return axios.get(`${API}/readings`, { params });
};
