import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Lightbulb } from "lucide-react";

// Mock Data based on the API schema
const mockResponse = {
  answers: {
    rag_only: "Based on text similarity in the policy documents, Jane Doe appears to manage Project Alpha. This is derived from section 3.2 of the 'Organizational Overview'.",
    kg_only: "The Knowledge Graph explicitly states that Jane Doe (ID: P_102) holds the relationship MANAGES with Project Alpha (ID: Proj_A).",
    hybrid: "Jane Doe is responsible for Project Alpha. This is confirmed by her role as Project Manager in the organizational structure (KG) and supported by her recent activity report mentioning her leadership on the project (RAG)."
  },
  suggested_enhancements: "Context about the project's budget could improve this answer."
};

export const QueryResultsView = () => {
  return (
    <div className="p-4">
      <h2 className="text-xl font-semibold mb-4">Query Results</h2>
      <Tabs defaultValue="hybrid" className="w-full">
        <TabsList className="grid w-full grid-cols-3">
          <TabsTrigger value="hybrid">Hybrid (Best)</TabsTrigger>
          <TabsTrigger value="kg_only">KG Only</TabsTrigger>
          <TabsTrigger value="rag_only">RAG Only</TabsTrigger>
        </TabsList>

        {/* Tab Content Styling - Adding mt-2 for spacing */}
        <TabsContent value="hybrid" className="p-4 border border-border rounded-md bg-card mt-2">
          <p>{mockResponse.answers.hybrid}</p>
        </TabsContent>
        <TabsContent value="kg_only" className="p-4 border border-border rounded-md bg-card mt-2">
           <p>{mockResponse.answers.kg_only}</p>
        </TabsContent>
        <TabsContent value="rag_only" className="p-4 border border-border rounded-md bg-card mt-2">
           <p>{mockResponse.answers.rag_only}</p>
        </TabsContent>
      </Tabs>

      {/* Suggested Enhancements Section */}
      <div className="mt-6 p-4 bg-muted rounded-lg border border-border">
        <h3 className="font-medium mb-2 flex items-center">
            <Lightbulb className="w-4 h-4 mr-2 text-yellow-500"/> Suggested Enhancements
        </h3>
        <p className="text-sm text-muted-foreground">{mockResponse.suggested_enhancements}</p>
      </div>
    </div>
  );
};