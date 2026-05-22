"use client";

import { useState } from "react";
import axios from "axios";
import { motion } from "framer-motion";
import {
  Upload,
  Briefcase,
  Sparkles,
  ArrowRight,
  FileText,
  CheckCircle2,
  Target,
  Zap,
  ExternalLink,
} from "lucide-react";

type Job = {
  job_id: string;
  job_title: string;
  company: string;
  location: string;
  salary: string;
  job_link: string;
  source: string;
  match_score: number;
  match_reason: string;
};

type ApiResult = {
  thread_id: string;
  profile: {
    candidate_name: string;
    email: string;
    phone: string;
    resume_summary: string;
    experience_level: string;
    skills: string[];
    education: string[];
    projects: string[];
    recommended_roles: string[];
  };
  ats_report: {
    ats_score: number;
    score_label: string;
    strengths: string[];
    missing_keywords: string[];
    formatting_issues: string[];
    improvement_actions: string[];
  };
  jobs: Job[];
};

export default function Home() {
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [targetRole, setTargetRole] = useState("");
  const [location, setLocation] = useState("Bangalore");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<ApiResult | null>(null);

  const analyzeResume = async () => {
    if (!resumeFile) {
      alert("Please upload your PDF resume first.");
      return;
    }

    if (!targetRole.trim()) {
      alert("Please enter the target role.");
      return;
    }

    try {
      setLoading(true);
      setResult(null);

      const formData = new FormData();
      formData.append("file", resumeFile);
      formData.append("target_role", targetRole);
      formData.append("location", location || "Bangalore");

      const response = await axios.post<ApiResult>(
       "https://autojob-ai-2.onrender.com/api/analyze-resume",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert("Backend connection failed. Make sure FastAPI is running on http://127.0.0.1:8000");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="relative min-h-screen overflow-hidden bg-black text-white">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_left,#2563eb33,transparent_32%),radial-gradient(circle_at_bottom_right,#9333ea33,transparent_32%)]" />
      <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.035)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.035)_1px,transparent_1px)] bg-[size:50px_50px]" />

      <nav className="relative z-20 flex items-center justify-between border-b border-white/10 px-8 py-6 backdrop-blur-xl">
        <h1 className="bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-3xl font-extrabold text-transparent">
          AutoJob AI
        </h1>

        <button className="rounded-xl border border-white/10 bg-white/5 px-5 py-2 text-sm font-medium backdrop-blur-xl transition hover:bg-white/10">
          AI Career Assistant
        </button>
      </nav>

      <section className="relative z-10 mx-auto flex min-h-[90vh] max-w-7xl flex-col items-center justify-center px-6 py-16 text-center">
        <motion.div
          initial={{ opacity: 0, y: 60 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
        >
          <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-purple-500/20 bg-purple-500/10 px-5 py-2 text-sm text-purple-300 backdrop-blur-xl">
            <Sparkles size={16} />
            AI Powered Resume Intelligence
          </div>

          <h1 className="max-w-6xl bg-gradient-to-r from-white via-blue-200 to-purple-300 bg-clip-text text-6xl font-black leading-tight text-transparent md:text-8xl">
            Land Your Dream Job
            <br />
            With AI Automation
          </h1>

          <p className="mx-auto mt-8 max-w-3xl text-lg leading-relaxed text-gray-400 md:text-2xl">
            Upload your resume, optimize ATS score, discover real high-match jobs,
            and open verified application links.
          </p>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 70 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3, duration: 1 }}
          className="mt-16 w-full max-w-5xl rounded-3xl border border-white/10 bg-white/5 p-8 shadow-2xl shadow-purple-500/10 backdrop-blur-2xl"
        >
          <div className="grid gap-6 md:grid-cols-2">
            <label className="cursor-pointer rounded-2xl border border-dashed border-white/20 bg-black/30 p-8 transition hover:border-blue-400/50">
              <input
                type="file"
                accept="application/pdf"
                className="hidden"
                onChange={(e) => {
                  const file = e.target.files?.[0];
                  if (file) setResumeFile(file);
                }}
              />

              <div className="flex flex-col items-center justify-center text-center">
                <div className="rounded-2xl bg-blue-500/10 p-5">
                  {resumeFile ? (
                    <CheckCircle2 className="text-green-400" size={40} />
                  ) : (
                    <Upload className="text-blue-400" size={40} />
                  )}
                </div>

                <h2 className="mt-5 text-2xl font-bold">
                  {resumeFile ? "Resume Selected" : "Upload Resume"}
                </h2>

                <p className="mt-3 break-all text-gray-400">
                  {resumeFile ? resumeFile.name : "Select your PDF resume"}
                </p>

                <div className="mt-6 rounded-2xl bg-gradient-to-r from-blue-500 to-purple-500 px-6 py-3 font-semibold transition hover:scale-105">
                  {resumeFile ? "Change File" : "Choose File"}
                </div>
              </div>
            </label>

            <div className="rounded-2xl border border-white/10 bg-black/30 p-8">
              <div className="flex items-center gap-3">
                <Briefcase className="text-purple-400" />
                <h2 className="text-2xl font-bold">Target Role</h2>
              </div>

              <p className="mt-4 text-gray-400">
                Tell AI what role you are applying for.
              </p>

              <input
                type="text"
                value={targetRole}
                onChange={(e) => setTargetRole(e.target.value)}
                placeholder="Ex: AI Engineer, Data Scientist..."
                className="mt-6 w-full rounded-2xl border border-white/10 bg-white/5 px-5 py-4 text-white outline-none backdrop-blur-xl transition focus:border-purple-400"
              />

              <input
                type="text"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                placeholder="Location"
                className="mt-4 w-full rounded-2xl border border-white/10 bg-white/5 px-5 py-4 text-white outline-none backdrop-blur-xl transition focus:border-blue-400"
              />

              <button
                onClick={analyzeResume}
                disabled={loading}
                className="mt-8 flex w-full items-center justify-center gap-2 rounded-2xl bg-white px-6 py-4 font-bold text-black transition hover:scale-[1.02] disabled:cursor-not-allowed disabled:opacity-60"
              >
                {loading ? "Analyzing Resume..." : "Analyze Resume"}
                <ArrowRight size={18} />
              </button>
            </div>
          </div>
        </motion.div>

        {result && (
          <section className="mt-14 w-full max-w-6xl text-left">
            <div className="grid gap-6 lg:grid-cols-[0.8fr_1.2fr]">
              <div className="rounded-3xl border border-white/10 bg-white/[0.05] p-8 backdrop-blur-2xl">
                <p className="text-sm uppercase tracking-[0.3em] text-purple-300">
                  ATS Score
                </p>

                <h2 className="mt-4 text-7xl font-black text-green-400">
                  {result.ats_report.ats_score}
                  <span className="text-3xl text-white">/100</span>
                </h2>

                <p className="mt-3 text-xl font-bold">
                  {result.ats_report.score_label}
                </p>

                <p className="mt-5 text-gray-400">
                  {result.profile.resume_summary}
                </p>

                <div className="mt-6 h-3 overflow-hidden rounded-full bg-white/10">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-green-400 to-blue-500"
                    style={{ width: `${result.ats_report.ats_score}%` }}
                  />
                </div>
              </div>

              <div className="rounded-3xl border border-white/10 bg-white/[0.05] p-8 backdrop-blur-2xl">
                <h3 className="text-3xl font-black">
                  Resume Review
                </h3>

                <div className="mt-6 grid gap-4 md:grid-cols-2">
                  <div>
                    <h4 className="font-bold text-green-300">Strengths</h4>
                    <ul className="mt-3 space-y-2 text-sm text-gray-300">
                      {result.ats_report.strengths.map((item, index) => (
                        <li key={index} className="rounded-xl bg-white/5 p-3">
                          {item}
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div>
                    <h4 className="font-bold text-yellow-300">Missing Keywords</h4>
                    <div className="mt-3 flex flex-wrap gap-2">
                      {result.ats_report.missing_keywords.map((item, index) => (
                        <span
                          key={index}
                          className="rounded-full bg-yellow-500/10 px-3 py-2 text-sm text-yellow-200"
                        >
                          {item}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <div className="mt-8 rounded-3xl border border-white/10 bg-white/[0.05] p-8 backdrop-blur-2xl">
              <h3 className="text-3xl font-black">
                Improvement Actions
              </h3>

              <div className="mt-6 grid gap-4 md:grid-cols-2">
                {result.ats_report.improvement_actions.map((item, index) => (
                  <div
                    key={index}
                    className="rounded-2xl border border-white/10 bg-black/30 p-5 text-gray-300"
                  >
                    {item}
                  </div>
                ))}
              </div>
            </div>

            <div className="mt-8 rounded-3xl border border-white/10 bg-white/[0.05] p-8 backdrop-blur-2xl">
              <h3 className="text-3xl font-black">
                Real Matching Jobs
              </h3>

              <p className="mt-3 text-gray-400">
                Click Apply Now to open the real application page in a new tab.
              </p>

              <div className="mt-8 grid gap-6">
                {result.jobs.length === 0 ? (
                  <p className="rounded-2xl bg-red-500/10 p-5 text-red-200">
                    No jobs returned. Check backend job API configuration.
                  </p>
                ) : (
                  result.jobs.map((job) => (
                    <div
                      key={job.job_id}
                      className="rounded-3xl border border-white/10 bg-black/40 p-6"
                    >
                      <div className="flex flex-col gap-5 md:flex-row md:items-center md:justify-between">
                        <div>
                          <h4 className="text-2xl font-bold">
                            {job.job_title}
                          </h4>

                          <p className="mt-2 text-gray-400">
                            {job.company} • {job.location} • {job.source}
                          </p>

                          <p className="mt-4 max-w-3xl text-sm leading-relaxed text-gray-500">
                            {job.match_reason}
                          </p>
                        </div>

                        <div className="flex flex-col gap-3 md:items-end">
                          <span className="rounded-full bg-green-500/15 px-4 py-2 text-sm font-bold text-green-300">
                            {job.match_score}% Match
                          </span>

                          <button
                            onClick={() => window.open(job.job_link, "_blank")}
                            className="flex items-center gap-2 rounded-2xl bg-gradient-to-r from-blue-500 to-purple-500 px-6 py-3 font-bold transition hover:scale-105"
                          >
                            Apply Now
                            <ExternalLink size={18} />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          </section>
        )}

        <section className="mt-14 grid w-full max-w-5xl gap-6 md:grid-cols-3">
          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <FileText className="text-blue-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">ATS Intelligence</h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Get a detailed ATS score with resume optimization insights.
            </p>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <Target className="text-purple-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">Job Matching</h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Discover real opportunities using your resume and role.
            </p>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <Zap className="text-pink-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">Smart Apply Links</h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Open verified job application pages directly.
            </p>
          </div>
        </section>
      </section>
    </main>
  );
}