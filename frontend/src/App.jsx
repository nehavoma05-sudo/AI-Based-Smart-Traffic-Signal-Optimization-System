import { useCallback, useEffect, useMemo, useState } from "react";
import Header from "./components/Header.jsx";
import ControlPanel from "./components/ControlPanel.jsx";
import SignalCard from "./components/SignalCard.jsx";
import RoadCard from "./components/RoadCard.jsx";
import StatisticsPanel from "./components/StatisticsPanel.jsx";
import DecisionHistory from "./components/DecisionHistory.jsx";
import SnapshotGallery from "./components/SnapshotGallery.jsx";
import { api } from "./services/api.js";
import { ROADS } from "./utils/traffic.js";

export default function App() {
  const [health, setHealth] = useState(null);
  const [trafficData, setTrafficData] = useState([]);
  const [signalState, setSignalState] = useState(null);
  const [latestDecision, setLatestDecision] = useState(null);
  const [snapshotPaths, setSnapshotPaths] = useState({});
  const [decisions, setDecisions] = useState([]);
  const [message, setMessage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(null);
  const [snapshotVersion, setSnapshotVersion] = useState(Date.now());
  const [currentTime, setCurrentTime] = useState(new Date());

  const trafficByRoad = useMemo(() => {
    return Object.fromEntries(trafficData.map((road) => [road.road_id, road]));
  }, [trafficData]);

  const highestCongestionRoad = useMemo(() => {
    if (!trafficData.length) return null;
    return trafficData.reduce((highest, road) => {
      const roadScore = Number(road.congestion_score ?? 0);
      const highestScore = Number(highest?.congestion_score ?? -1);
      return roadScore > highestScore ? road : highest;
    }, null)?.road_id;
  }, [trafficData]);

  const visualActiveRoad = highestCongestionRoad || signalState?.active_road || latestDecision?.selected_road;
  const activeTraffic = trafficByRoad[visualActiveRoad];

  const rememberDecision = useCallback((decision) => {
    if (!decision) return;
    setDecisions((existing) => {
      const id = decision.id || `${decision.selected_road}-${decision.created_at || decision.time}`;
      const filtered = existing.filter((item) => (item.id || `${item.selected_road}-${item.created_at || item.time}`) !== id);
      return [{ ...decision, time: decision.created_at || new Date().toISOString() }, ...filtered].slice(0, 20);
    });
  }, []);

  const setSuccess = (text) => setMessage({ type: "success", text });
  const setError = (error) => setMessage({ type: "error", text: error.message || String(error) });

  const refreshDashboard = useCallback(async ({ quiet = false } = {}) => {
    try {
      if (!quiet) setLoading(true);
      const [dashboard, status] = await Promise.all([api.dashboard(), api.signalStatus()]);
      setTrafficData(dashboard.traffic_data || []);
      setSignalState(status || dashboard.signal_state);
      setLatestDecision(dashboard.latest_signal_decision || null);
      setSnapshotPaths(dashboard.snapshot_image_paths || {});
      rememberDecision(dashboard.latest_signal_decision);
      setHealth(await api.health().catch(() => null));
      setLastUpdated(new Date().toISOString());
      setSnapshotVersion(Date.now());
      if (!quiet) setSuccess("Dashboard refreshed.");
    } catch (error) {
      setError(error);
    } finally {
      if (!quiet) setLoading(false);
    }
  }, [rememberDecision]);

  const refreshStatusOnly = useCallback(async () => {
    try {
      const status = await api.signalStatus();
      const activeRoadChanged = status.active_road && status.active_road !== signalState?.active_road;
      setSignalState(status);
      setLastUpdated(new Date().toISOString());
      if (status.time_remaining === 0 || activeRoadChanged) {
        refreshDashboard({ quiet: true });
      }
    } catch (error) {
      setError(error);
    }
  }, [refreshDashboard, signalState?.active_road]);

  const startController = async () => {
    try {
      setLoading(true);
      const result = await api.startController();
      setSuccess(result.message);
      await refreshDashboard({ quiet: true });
    } catch (error) {
      setError(error);
    } finally {
      setLoading(false);
    }
  };

  const stopController = async () => {
    try {
      setLoading(true);
      const result = await api.stopController();
      setSuccess(result.message);
      await refreshDashboard({ quiet: true });
    } catch (error) {
      setError(error);
    } finally {
      setLoading(false);
    }
  };

  const runOneCycle = async () => {
    try {
      setLoading(true);
      const result = await api.runNextCycle();
      setTrafficData(result.traffic_data || []);
      setSnapshotVersion(Date.now());
      rememberDecision({
        selected_road: result.selected_road,
        green_time: result.green_time,
        congestion_score: result.congestion_score,
        status: "GREEN_ASSIGNED",
        created_at: new Date().toISOString(),
      });
      setSuccess(`Assigned green signal to ${result.selected_road}.`);
      await refreshDashboard({ quiet: true });
    } catch (error) {
      setError(error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    refreshDashboard({ quiet: true });
  }, [refreshDashboard]);

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  useEffect(() => {
    if (!signalState?.is_running) return undefined;
    const timer = setInterval(refreshStatusOnly, 1000);
    return () => clearInterval(timer);
  }, [signalState?.is_running, refreshStatusOnly]);

  useEffect(() => {
    if (!signalState?.is_running) return undefined;
    const timer = setInterval(() => refreshDashboard({ quiet: true }), 5000);
    return () => clearInterval(timer);
  }, [signalState?.is_running, refreshDashboard]);

  return (
    <div className="app-shell">
      <div className="ambient ambient-a" />
      <div className="ambient ambient-b" />
      <Header status={signalState} currentTime={currentTime} lastUpdated={lastUpdated} />

      {!health && <div className="backend-warning">Backend may be unavailable. Check FastAPI on http://127.0.0.1:8000.</div>}

      <main className="dashboard-grid">
        <ControlPanel
          loading={loading}
          message={message}
          onStart={startController}
          onStop={stopController}
          onCycle={runOneCycle}
          onRefresh={() => refreshDashboard()}
        />

        <SignalCard
          status={signalState}
          activeRoad={visualActiveRoad}
          activeTraffic={activeTraffic}
          latestDecision={latestDecision}
        />
        <StatisticsPanel traffic={trafficData} status={signalState} />

        <section className="roads-grid">
          {ROADS.map((roadId) => (
            <RoadCard key={roadId} roadId={roadId} traffic={trafficByRoad[roadId]} activeRoad={visualActiveRoad} />
          ))}
        </section>

        <DecisionHistory decisions={decisions} />
        <SnapshotGallery trafficByRoad={trafficByRoad} snapshotVersion={snapshotVersion} />
      </main>
    </div>
  );
}
