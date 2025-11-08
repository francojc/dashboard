/**
 * API Client for Dashboard Backend
 */
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface WeatherData {
  current: {
    temp: number;
    feels_like: number;
    temp_unit: string;
    description: string;
    icon: string;
    humidity: number;
    wind_speed: number;
    wind_unit: string;
    pressure: number;
    visibility: number;
    clouds: number;
  };
  forecast: Array<{
    day: string;
    date: string;
    temp_high: number;
    temp_low: number;
    icon: string;
    description: string;
  }>;
  hourly: Array<{
    time: string;
    temp: number;
    icon: string;
    description: string;
  }>;
  alerts: Array<any>;
}

export interface CalendarEvent {
  id: string;
  title: string;
  start: string;
  end: string;
  calendar_name: string;
  color: string;
  all_day: boolean;
}

export interface RSSArticle {
  title: string;
  link: string;
  summary: string;
  source: string;
  published: string | null;
}

export interface TrafficDestination {
  name: string;
  duration: number;
  distance: number;
  status: string;
}

export interface DashboardData {
  weather: WeatherData | null;
  calendar: CalendarEvent[];
  rss: RSSArticle[];
  traffic: TrafficDestination[];
  timestamp: string;
}

export const api = {
  // Get all dashboard data in one request
  getDashboardData: async (): Promise<DashboardData> => {
    const { data } = await apiClient.get<DashboardData>('/api/dashboard');
    return data;
  },

  // Individual endpoints
  getWeather: async (): Promise<WeatherData> => {
    const { data } = await apiClient.get<WeatherData>('/api/weather');
    return data;
  },

  getCalendar: async (days: number = 7): Promise<CalendarEvent[]> => {
    const { data } = await apiClient.get<CalendarEvent[]>('/api/calendar/events', {
      params: { days },
    });
    return data;
  },

  getRSS: async (): Promise<RSSArticle[]> => {
    const { data } = await apiClient.get<RSSArticle[]>('/api/rss/articles');
    return data;
  },

  getTraffic: async (): Promise<TrafficDestination[]> => {
    const { data } = await apiClient.get<TrafficDestination[]>('/api/traffic/destinations');
    return data;
  },

  // Health check
  healthCheck: async (): Promise<any> => {
    const { data } = await apiClient.get('/health');
    return data;
  },
};

export default api;
