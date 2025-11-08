/**
 * Time Widget - Large Time Display
 */
import { motion } from 'framer-motion';
import { format } from 'date-fns';
import { Clock, Calendar } from 'lucide-react';

interface TimeWidgetProps {
  currentTime: Date;
}

const TimeWidget = ({ currentTime }: TimeWidgetProps) => {
  return (
    <motion.div
      className="widget min-h-[200px]"
      whileHover={{ scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="flex flex-col items-center justify-center flex-1">
        <div className="flex items-center gap-2 mb-4">
          <Clock className="w-8 h-8 text-accent-cyan" />
          <h2 className="text-2xl font-bold text-accent-cyan">Current Time</h2>
        </div>

        <div className="text-center">
          <motion.div
            className="text-7xl md:text-8xl font-mono font-bold text-gradient mb-2"
            key={currentTime.getSeconds()}
            initial={{ opacity: 0.8 }}
            animate={{ opacity: 1 }}
          >
            {format(currentTime, 'HH:mm:ss')}
          </motion.div>

          <div className="flex items-center justify-center gap-2 text-gray-400">
            <Calendar className="w-5 h-5" />
            <span className="text-xl">
              {format(currentTime, 'EEEE, MMMM d, yyyy')}
            </span>
          </div>

          <div className="mt-4 text-sm text-gray-500">
            Week {format(currentTime, 'w')} • Day {format(currentTime, 'D')}
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default TimeWidget;
