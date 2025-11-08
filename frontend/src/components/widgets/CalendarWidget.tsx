/**
 * Calendar Widget - Upcoming Events
 */
import { motion } from 'framer-motion';
import { Calendar as CalendarIcon, Clock } from 'lucide-react';
import { format, parseISO, isToday, isTomorrow } from 'date-fns';
import type { CalendarEvent } from '../../lib/api';

interface CalendarWidgetProps {
  events: CalendarEvent[];
}

const CalendarWidget = ({ events }: CalendarWidgetProps) => {
  const getDateLabel = (dateString: string) => {
    const date = parseISO(dateString);
    if (isToday(date)) return 'Today';
    if (isTomorrow(date)) return 'Tomorrow';
    return format(date, 'MMM d');
  };

  const getTimeLabel = (start: string, end: string, allDay: boolean) => {
    if (allDay) return 'All Day';
    return `${format(parseISO(start), 'h:mm a')} - ${format(parseISO(end), 'h:mm a')}`;
  };

  const upcomingEvents = events.slice(0, 10);

  return (
    <motion.div
      className="widget min-h-[400px]"
      whileHover={{ scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="widget-header">
        <CalendarIcon className="w-6 h-6" />
        <h2>Upcoming Events</h2>
        <span className="ml-auto text-sm text-gray-500">
          {events.length} events
        </span>
      </div>

      <div className="flex-1 overflow-y-auto custom-scrollbar space-y-3">
        {upcomingEvents.length === 0 ? (
          <div className="text-center text-gray-500 py-8">
            No upcoming events
          </div>
        ) : (
          upcomingEvents.map((event, index) => (
            <motion.div
              key={event.id}
              className="p-3 rounded-lg bg-white/5 hover:bg-white/10 border-l-4 transition-colors"
              style={{ borderLeftColor: event.color }}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.05 }}
              whileHover={{ x: 4 }}
            >
              <div className="flex items-start justify-between gap-3">
                <div className="flex-1">
                  <h3 className="font-semibold text-white mb-1 line-clamp-1">
                    {event.title}
                  </h3>
                  <div className="flex items-center gap-2 text-sm text-gray-400">
                    <Clock className="w-3 h-3" />
                    <span>{getTimeLabel(event.start, event.end, event.all_day)}</span>
                  </div>
                  <div className="text-xs text-gray-500 mt-1">
                    {event.calendar_name}
                  </div>
                </div>
                <div className="text-xs font-semibold text-accent-cyan whitespace-nowrap">
                  {getDateLabel(event.start)}
                </div>
              </div>
            </motion.div>
          ))
        )}
      </div>
    </motion.div>
  );
};

export default CalendarWidget;
