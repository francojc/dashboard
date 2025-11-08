/**
 * Main Dashboard Component - Landscape Optimized Layout
 */
import { useQuery } from '@tanstack/react-query';
import { motion } from 'framer-motion';
import { Clock } from 'lucide-react';
import { useState, useEffect } from 'react';
import { format } from 'date-fns';

import api from '../lib/api';
import WeatherWidget from './widgets/WeatherWidget';
import CalendarWidget from './widgets/CalendarWidget';
import RSSWidget from './widgets/RSSWidget';
import TrafficWidget from './widgets/TrafficWidget';
import TimeWidget from './widgets/TimeWidget';

const Dashboard = () => {
  const [currentTime, setCurrentTime] = useState(new Date());

  // Update time every second
  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentTime(new Date());
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  // Fetch all dashboard data
  const { data, isLoading, error } = useQuery({
    queryKey: ['dashboard'],
    queryFn: api.getDashboardData,
    refetchInterval: 900000, // Refetch every 15 minutes
    staleTime: 600000, // Data stays fresh for 10 minutes
  });

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-2xl text-accent-cyan animate-pulse">Loading Dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-red-400">Error loading dashboard data</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen p-4 md:p-6 lg:p-8">
      {/* Header */}
      <motion.header
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-6"
      >
        <div className="flex items-center justify-between glass-card p-4">
          <div>
            <h1 className="text-3xl font-bold text-gradient">Dashboard</h1>
            <p className="text-sm text-gray-400 mt-1">
              {format(currentTime, 'EEEE, MMMM d, yyyy')}
            </p>
          </div>
          <div className="flex items-center gap-2 text-accent-cyan">
            <Clock className="w-5 h-5" />
            <span className="text-2xl font-mono">
              {format(currentTime, 'HH:mm:ss')}
            </span>
          </div>
        </div>
      </motion.header>

      {/* Main Grid - Landscape Optimized */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 lg:gap-6">
        {/* Left Column - Time & Weather */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.1 }}
          className="lg:col-span-4 space-y-4 lg:space-y-6"
        >
          <TimeWidget currentTime={currentTime} />
          {data?.weather && <WeatherWidget weather={data.weather} />}
        </motion.div>

        {/* Center Column - Calendar & Traffic */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="lg:col-span-4 space-y-4 lg:space-y-6"
        >
          <CalendarWidget events={data?.calendar || []} />
          {data?.traffic && <TrafficWidget destinations={data.traffic} />}
        </motion.div>

        {/* Right Column - RSS News Feed */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
          className="lg:col-span-4"
        >
          <RSSWidget articles={data?.rss || []} />
        </motion.div>
      </div>

      {/* Footer Ticker */}
      <motion.footer
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.4 }}
        className="mt-6 glass-card p-2 overflow-hidden"
      >
        <div className="flex items-center gap-8 ticker-animate">
          {data?.rss?.map((article, index) => (
            <div key={index} className="flex items-center gap-2 whitespace-nowrap">
              <span className="text-accent-cyan font-semibold">{article.source}</span>
              <span className="text-gray-300">{article.title}</span>
              <span className="text-gray-600">•</span>
            </div>
          ))}
          {/* Duplicate for seamless loop */}
          {data?.rss?.map((article, index) => (
            <div key={`dup-${index}`} className="flex items-center gap-2 whitespace-nowrap">
              <span className="text-accent-cyan font-semibold">{article.source}</span>
              <span className="text-gray-300">{article.title}</span>
              <span className="text-gray-600">•</span>
            </div>
          ))}
        </div>
      </motion.footer>
    </div>
  );
};

export default Dashboard;
