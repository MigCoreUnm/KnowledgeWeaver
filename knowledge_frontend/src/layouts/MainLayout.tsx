

import React from "react";

// This component will wrap your entire application
export const MainLayout = ({ children }: { children: React.ReactNode }) => {
  return (
    // The gradient now uses the deep purple and magenta from your theme
    <main className="dark min-h-screen bg-gradient-to-br from-[#0f0840] to-[#3f061f] text-gray-200">
      {/* The container below adds some padding and centers the content */}
      <div className="container mx-auto p-8">
        {children}
      </div>
    </main>
  );
};
