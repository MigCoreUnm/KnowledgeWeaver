// src/layouts/DashboardLayout.tsx (Mockup)
import { QuestionInput } from '@/features/query/QuestionInput';
// Mock imports for the feature containers
const IngestionHub = () => <div className="p-4">Ingestion Hub Placeholder</div>;
const GraphCanvas = () => <div className="h-full bg-muted/50">Graph Canvas Placeholder</div>;
const ContextPanel = () => <div className="p-4">Context Panel Placeholder</div>;

export const DashboardLayout = () => {
  return (
    <div className="flex flex-col h-screen bg-background text-foreground">
      {/* Header */}
      <header className="p-4 border-b border-border shadow-md flex items-center justify-between">
        <h1 className="text-2xl font-bold text-primary">Knowledge Weaver</h1>
        <div className="w-1/2">
          {/* We will design QuestionInput shortly */}
          <QuestionInput />
        </div>
        <div className="w-16"></div> {/* Placeholder for balance */}
      </header>

      {/* Main Content Area */}
      <div className="flex flex-1 overflow-hidden">

        {/* [A] Left Panel - Ingestion (Approx 20% width) */}
        <aside className="w-1/5 border-r border-border overflow-y-auto">
          <IngestionHub />
        </aside>

        {/* [B] Center Canvas - Graph (Flexible width) */}
        <main className="flex-1 overflow-hidden">
          <GraphCanvas />
        </main>

        {/* [C] Right Panel - Context (Approx 25% width) */}
        <aside className="w-1/4 border-l border-border overflow-y-auto">
          <ContextPanel />
        </aside>
      </div>
    </div>
  );
};