// src/features/query/QuestionInput.tsx (Mockup)
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { Send } from "lucide-react";

export const QuestionInput = () => {
  return (
    <div className="flex items-center space-x-2">
      <Input
        type="text"
        placeholder="Ask a question about your knowledge base..."
        className="flex-1"
      />
      {/* Using the 'default' variant which uses the Primary color */}
      <Button type="submit" size="icon">
        <Send className="h-4 w-4" />
      </Button>
    </div>
  );
};