// src/features/ingestion/IngestionHub.tsx (Mockup)
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { UploadCloud } from "lucide-react";

export const IngestionHub = () => {
  // Mock state to visualize both states
  const isProcessing = true;
  const progressValue = 60;
  const statusMessage = "Extracting entities...";

  return (
    <div className="space-y-6 p-4">
      <Card>
        <CardHeader>
          <CardTitle>Upload Data</CardTitle>
          <CardDescription>Drag and drop a .zip file with documents.</CardDescription>
        </CardHeader>
        <CardContent>
          {/* The Drop Zone */}
          <div className="border-2 border-dashed border-border p-10 rounded-lg text-center hover:border-primary transition-colors cursor-pointer">
            <UploadCloud className="mx-auto h-10 w-10 text-muted-foreground" />
            <p className="mt-2 text-sm text-muted-foreground">Click or Drag Files Here</p>
          </div>
          <Button className="w-full mt-4" disabled={isProcessing}>
            Start Ingestion
          </Button>
        </CardContent>
      </Card>

      {/* Status Monitor (Visible when processing) */}
      {isProcessing && (
        <Card>
          <CardHeader>
            <CardTitle>Status Monitor</CardTitle>
            <CardDescription>Task ID: task_a1b2c3d4</CardDescription>
          </CardHeader>
          <CardContent>
            <p className="text-sm mb-2">Status: {statusMessage}</p>
            {/* The Progress bar uses the Primary color by default */}
            <Progress value={progressValue} className="w-full" />
            <p className="text-right text-sm mt-1 text-muted-foreground">{progressValue}%</p>
          </CardContent>
        </Card>
      )}
    </div>
  );
};