/**
 * Traffic Widget - Travel Times
 */
import { motion } from 'framer-motion';
import { MapPin, Navigation, Clock } from 'lucide-react';
import type { TrafficDestination } from '../../lib/api';

interface TrafficWidgetProps {
  destinations: TrafficDestination[];
}

const TrafficWidget = ({ destinations }: TrafficWidgetProps) => {
  const getStatusColor = (status: string) => {
    const colors: Record<string, string> = {
      normal: '#10B981',
      slow: '#F59E0B',
      congested: '#EF4444',
    };
    return colors[status] || '#6B7280';
  };

  const getStatusLabel = (status: string) => {
    return status.charAt(0).toUpperCase() + status.slice(1);
  };

  return (
    <motion.div
      className="widget min-h-[250px]"
      whileHover={{ scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="widget-header">
        <Navigation className="w-6 h-6" />
        <h2>Travel Times</h2>
      </div>

      <div className="space-y-3">
        {destinations.length === 0 ? (
          <div className="text-center text-gray-500 py-8">
            No destinations configured
          </div>
        ) : (
          destinations.map((dest, index) => (
            <motion.div
              key={index}
              className="p-4 rounded-lg bg-white/5 hover:bg-white/10 transition-colors"
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.1 }}
              whileHover={{ x: 4 }}
            >
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center gap-2">
                  <MapPin className="w-5 h-5 text-accent-cyan" />
                  <span className="font-semibold text-white">{dest.name}</span>
                </div>
                <div
                  className="text-xs font-bold px-2 py-1 rounded"
                  style={{
                    backgroundColor: `${getStatusColor(dest.status)}20`,
                    color: getStatusColor(dest.status),
                  }}
                >
                  {getStatusLabel(dest.status)}
                </div>
              </div>

              <div className="flex items-center justify-between text-sm">
                <div className="flex items-center gap-4">
                  <div className="flex items-center gap-1 text-gray-400">
                    <Clock className="w-4 h-4" />
                    <span className="font-semibold text-white">{dest.duration} min</span>
                  </div>
                  <div className="text-gray-500">
                    {dest.distance.toFixed(1)} miles
                  </div>
                </div>
              </div>
            </motion.div>
          ))
        )}
      </div>
    </motion.div>
  );
};

export default TrafficWidget;
