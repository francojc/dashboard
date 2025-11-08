/**
 * RSS Widget - News Feed
 */
import { motion } from 'framer-motion';
import { Newspaper, ExternalLink } from 'lucide-react';
import { formatDistanceToNow } from 'date-fns';
import type { RSSArticle } from '../../lib/api';

interface RSSWidgetProps {
  articles: RSSArticle[];
}

const RSSWidget = ({ articles }: RSSWidgetProps) => {
  const getSourceColor = (source: string) => {
    const colors: Record<string, string> = {
      'BBC News': '#BB1919',
      'TechCrunch': '#0A7E07',
      'Higher Ed': '#2B5797',
      'The Chronicle': '#D84315',
    };
    return colors[source] || '#64ffda';
  };

  const getTimeAgo = (published: string | null) => {
    if (!published) return '';
    try {
      return formatDistanceToNow(new Date(published), { addSuffix: true });
    } catch {
      return '';
    }
  };

  return (
    <motion.div
      className="widget min-h-[600px] lg:min-h-[800px]"
      whileHover={{ scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="widget-header">
        <Newspaper className="w-6 h-6" />
        <h2>Latest News</h2>
        <span className="ml-auto text-sm text-gray-500">
          {articles.length} articles
        </span>
      </div>

      <div className="flex-1 overflow-y-auto custom-scrollbar space-y-4">
        {articles.length === 0 ? (
          <div className="text-center text-gray-500 py-8">
            No news articles available
          </div>
        ) : (
          articles.map((article, index) => (
            <motion.a
              key={index}
              href={article.link}
              target="_blank"
              rel="noopener noreferrer"
              className="block p-4 rounded-lg bg-white/5 hover:bg-white/10 border border-white/5 hover:border-white/20 transition-all group"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.05 }}
              whileHover={{ y: -2 }}
            >
              <div className="flex items-start justify-between gap-3 mb-2">
                <div
                  className="text-xs font-bold px-2 py-1 rounded"
                  style={{
                    backgroundColor: `${getSourceColor(article.source)}20`,
                    color: getSourceColor(article.source),
                  }}
                >
                  {article.source}
                </div>
                <ExternalLink className="w-4 h-4 text-gray-500 group-hover:text-accent-cyan transition-colors" />
              </div>

              <h3 className="font-semibold text-white mb-2 line-clamp-2 group-hover:text-accent-cyan transition-colors">
                {article.title}
              </h3>

              {article.summary && (
                <p className="text-sm text-gray-400 line-clamp-3 mb-2">
                  {article.summary}
                </p>
              )}

              {article.published && (
                <div className="text-xs text-gray-600">
                  {getTimeAgo(article.published)}
                </div>
              )}
            </motion.a>
          ))
        )}
      </div>
    </motion.div>
  );
};

export default RSSWidget;
