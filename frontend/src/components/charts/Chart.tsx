import ReactECharts from 'echarts-for-react';
import { useMemo } from 'react';

interface ChartProps {
  options: Record<string, any>;
  height?: string | number;
  width?: string | number;
}

export function useChartTheme() {
  return useMemo(
    () => ({
      color: ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899'],
      backgroundColor: 'transparent',
      textStyle: {
        fontFamily: 'Inter, system-ui, sans-serif',
      },
      title: {
        textStyle: {
          color: '#F8FAFC',
          fontWeight: '600',
        },
        subtextStyle: {
          color: '#94A3B8',
        },
      },
      legend: {
        textStyle: {
          color: '#94A3B8',
        },
      },
      tooltip: {
        backgroundColor: '#1E293B',
        borderColor: '#334155',
        textStyle: {
          color: '#F8FAFC',
        },
      },
      xAxis: {
        axisLine: {
          lineStyle: {
            color: '#334155',
          },
        },
        axisLabel: {
          color: '#94A3B8',
        },
        splitLine: {
          lineStyle: {
            color: '#1E293B',
          },
        },
      },
      yAxis: {
        axisLine: {
          lineStyle: {
            color: '#334155',
          },
        },
        axisLabel: {
          color: '#94A3B8',
        },
        splitLine: {
          lineStyle: {
            color: '#1E293B',
          },
        },
      },
      grid: {
        borderColor: '#334155',
      },
    }),
    []
  );
}

export default function Chart({ options, height = 400, width = '100%' }: ChartProps) {
  const theme = useChartTheme();

  const mergedOptions = useMemo(
    () => ({
      ...theme,
      ...options,
    }),
    [theme, options]
  );

  return (
    <ReactECharts
      option={mergedOptions}
      style={{ height, width }}
      opts={{ renderer: 'canvas' }}
    />
  );
}

// Common chart configurations
export const lineChartOptions = (data: { xAxis: string[]; series: { name: string; data: number[] }[] }) => ({
  tooltip: { trigger: 'axis' },
  legend: { data: data.series.map((s) => s.name) },
  xAxis: { type: 'category', data: data.xAxis },
  yAxis: { type: 'value' },
  series: data.series.map((s) => ({
    name: s.name,
    type: 'line',
    smooth: true,
    data: s.data,
  })),
});

export const barChartOptions = (data: { xAxis: string[]; series: { name: string; data: number[] }[] }) => ({
  tooltip: { trigger: 'axis' },
  legend: { data: data.series.map((s) => s.name) },
  xAxis: { type: 'category', data: data.xAxis },
  yAxis: { type: 'value' },
  series: data.series.map((s) => ({
    name: s.name,
    type: 'bar',
    data: s.data,
  })),
});

export const pieChartOptions = (data: { name: string; value: number }[]) => ({
  tooltip: { trigger: 'item' },
  legend: { orient: 'vertical', left: 'left' },
  series: [
    {
      type: 'pie',
      radius: '60%',
      data: data,
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)',
        },
      },
    },
  ],
});

export const gaugeChartOptions = (value: number, title: string) => ({
  series: [
    {
      type: 'gauge',
      startAngle: 180,
      endAngle: 0,
      min: 0,
      max: 100,
      splitNumber: 5,
      itemStyle: {
        color: '#3B82F6',
      },
      progress: {
        show: true,
        width: 18,
      },
      pointer: {
        show: false,
      },
      axisLine: {
        lineStyle: {
          width: 18,
        },
      },
      axisTick: { show: false },
      splitLine: { show: false },
      axisLabel: { show: false },
      title: { show: false },
      detail: {
        valueAnimation: true,
        fontSize: 24,
        offsetCenter: [0, '30%'],
        formatter: '{value}%',
        color: '#F8FAFC',
      },
      data: [{ value }],
    },
  ],
});
