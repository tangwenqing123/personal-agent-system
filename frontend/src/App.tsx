import { Routes, Route, Navigate } from 'react-router-dom'
import Layout from './components/layout/Layout'
import Dashboard from './pages/Dashboard'
import BookList from './pages/BookList'
import BookDetail from './pages/BookDetail'
import Learning from './pages/Learning'
import HotTopics from './pages/HotTopics'
import TopicSelection from './pages/TopicSelection'
import ContentCreate from './pages/ContentCreate'
import Distribution from './pages/Distribution'
import DataFeedback from './pages/DataFeedback'
import Login from './pages/Login'
import ToastContainer from './components/common/Toast'

function App() {
  return (
    <>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/" element={<Layout />}>
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="books" element={<BookList />} />
          <Route path="books/:id" element={<BookDetail />} />
          <Route path="learning" element={<Learning />} />
          <Route path="topics" element={<HotTopics />} />
          <Route path="selection" element={<TopicSelection />} />
          <Route path="content" element={<ContentCreate />} />
          <Route path="distribution" element={<Distribution />} />
          <Route path="feedback" element={<DataFeedback />} />
        </Route>
      </Routes>
      <ToastContainer />
    </>
  )
}

export default App
