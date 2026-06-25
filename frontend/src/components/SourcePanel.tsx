import { Link2 } from 'lucide-react'

export interface Source {
  title?: string
  url?: string
  chunk_id?: string
  section?: string
}

interface SourcePanelProps {
  sources: Source[]
}

export default function SourcePanel({ sources }: SourcePanelProps) {
  if (!sources || sources.length === 0) return null

  return (
    <div className="mt-2 pt-2 border-t border-gray-700 space-y-1">
      <p className="text-xs text-gray-500 uppercase tracking-wide">Sources</p>
      <ul className="space-y-1">
        {sources.map((source, i) => (
          <li key={source.chunk_id ?? i} className="flex items-start gap-1.5 text-xs text-gray-400">
            <Link2 size={12} className="mt-0.5 shrink-0 text-gray-500" />
            {source.url ? (
              <a
                href={source.url}
                target="_blank"
                rel="noopener noreferrer"
                className="hover:text-indigo-400 transition-colors"
              >
                {source.title ?? source.url}
              </a>
            ) : (
              <span>{source.title ?? 'Untitled source'}</span>
            )}
          </li>
        ))}
      </ul>
    </div>
  )
}
