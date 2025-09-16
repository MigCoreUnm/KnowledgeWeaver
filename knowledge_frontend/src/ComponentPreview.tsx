import { Separator } from "@/components/ui/separator";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Loader2, AlertTriangle } from "lucide-react";

// Import the feature components
import { QuestionInput } from "@/features/query/QuestionInput";
import { IngestionUpload, IngestionStatus } from "@/features/ingestion/IngestionHub";
import { QueryResultsView } from "@/features/contextPanel/QueryResultsView";
import { GraphCanvas } from "@/features/graph/GraphCanvas";

// Helper component for organizing the showcase
const PreviewSection = ({ title, children }: { title: string, children: React.ReactNode }) => (
  <div className="mb-12">
    <h2 className="text-2xl font-semibold mb-4 text-primary">{title}</h2>
    <div className="p-4 border border-border rounded-lg bg-card shadow-lg">
      {children}
    </div>
  </div>
);

export const ComponentPreview = () => {
  return (
    // Apply the 'dark' class here to ensure the theme is active
    // bg-background and text-foreground are standard Shadcn/Tailwind classes
    <div className="dark text-foreground min-h-screen p-8">
      <h1 className="text-4xl font-bold mb-8">Knowledge Weaver Component Preview</h1>
      <Separator className="mb-8" />

       <PreviewSection title="1. Theme Primitives & Colors">
        <div className="space-y-6">
          {/* Buttons */}
          <div className="flex space-x-4 items-center">
            <Button>Primary</Button>
            <Button variant="secondary">Secondary</Button>
            <Button variant="outline">Outline</Button>
            <Button variant="destructive">Destructive</Button>
            <Button disabled>
              <Loader2 className="mr-2 h-4 w-4 animate-spin" />
              Loading
            </Button>
          </div>

          {/* Badges/Colors */}
          <div className="flex space-x-2">
            <Badge>Default</Badge>
            {/* Custom colors for graph nodes (using Tailwind classes) */}
            <Badge className="bg-cyan-500 hover:bg-cyan-600 text-white">Cyan (Project)</Badge>
            <Badge className="bg-purple-500 hover:bg-purple-600 text-white">Purple (Person)</Badge>
            <Badge className="bg-rose-500 hover:bg-rose-600 text-white">Rose (Policy)</Badge>
             <Badge className="bg-emerald-500 hover:bg-emerald-600 text-white">Emerald (Data)</Badge>
          </div>

          {/* Alerts */}
           <div className="max-w-md">
            <Alert variant="destructive">
                <AlertTriangle className="h-4 w-4" />
                <AlertTitle>Error</AlertTitle>
                <AlertDescription>Something went wrong with the operation.</AlertDescription>
            </Alert>
           </div>
        </div>
      </PreviewSection>

      <PreviewSection title="2. Global Query Input">
        <div className="max-w-2xl mx-auto">
         <QuestionInput />
        </div>
      </PreviewSection>

      {/* Displaying both states of the Ingestion Hub side-by-side */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <PreviewSection title="3a. Ingestion Hub (Upload State)">
            <div className="max-w-md">
                <IngestionUpload />
            </div>
        </PreviewSection>

        <PreviewSection title="3b. Ingestion Hub (Processing State)">
             <div className="max-w-md">
                <IngestionStatus />
            </div>
        </PreviewSection>
      </div>

      <PreviewSection title="4. Context Panel (Query Results)">
        <div className="max-w-xl">
         <QueryResultsView />
        </div>
      </PreviewSection>

      <PreviewSection title="5. Graph Canvas (React Flow)">
        {/* Graph needs a defined height container */}
        <div className="h-[500px] w-full">
            <GraphCanvas />
        </div>
      </PreviewSection>

    </div>
  );
};